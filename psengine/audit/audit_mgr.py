##################################### TERMS OF USE ###########################################
# The following code is provided for demonstration purpose only, and should not be used      #
# without independent verification. Recorded Future makes no representations or warranties,  #
# express, implied, statutory, or otherwise, regarding any aspect of this code or of the     #
# information it may retrieve, and provides it both strictly “as-is” and without assuming    #
# responsibility for any information it may retrieve. Recorded Future shall not be liable    #
# for, and you assume all risk of using, the foregoing. By using this code, Customer         #
# represents that it is solely responsible for having all necessary licenses, permissions,   #
# rights, and/or consents to connect to third party APIs, and that it is solely responsible  #
# for having all necessary licenses, permissions, rights, and/or consents to any data        #
# accessed from any third party API.                                                         #
##############################################################################################

import logging
from typing import Annotated, get_args

from pydantic import Field, validate_call
from typing_extensions import Doc

from ..endpoints import AUDIT_BASE_URL, EP_AUDIT_EVENT_SEARCH
from ..helpers import TimeHelpers, connection_exceptions, debug_call
from .client import AuditClient
from .constants import ALLOWED_EVENT_TYPES, DEFAULT_AUDIT_PAGE_SIZE, MAX_AUDIT_RESULTS
from .errors import LogSearchError
from .models import AuditEvent, SearchIn, audit_events_adapter


class AuditMgr:
    """Manager for Audit API."""

    def __init__(
        self,
        api_token: Annotated[
            str | None,
            Doc('The Audit API token. Defaults to RF_AUDIT_TOKEN environment variable.'),
        ] = None,
    ):
        """Initializes the `AuditMgr` object."""
        self.log = logging.getLogger('__name__')
        self.base_url = AUDIT_BASE_URL
        self.audit_client = AuditClient(api_token=api_token) if api_token else AuditClient()

    @debug_call
    @validate_call
    def search_logs(
        self,
        start_date: Annotated[
            str,
            Doc(
                'Start of the event log time window (ISO 8061 formatted, e.g.'
                '2026-12-01T12:15:00Z Maps to the `from` operator.'
            ),
        ],
        end_date: Annotated[
            str | None,
            Doc(
                'End of the event log time window (ISO  8061 formatted). Maps to the `to` operator.'
            ),
        ] = None,
        event_type: Annotated[
            ALLOWED_EVENT_TYPES | list[ALLOWED_EVENT_TYPES] | None, Doc('One or more event types.')
        ] = None,
        ip: Annotated[
            str | list[str] | None,
            Doc('Only return events whose source IP Address contains this value.'),
        ] = None,
        actor_email: Annotated[
            str | None, Doc('Only return events preformed by this actor.')
        ] = None,
        user_email: Annotated[
            str | None, Doc('Only return events that effected this user.')
        ] = None,
        results_per_page: Annotated[int, Field(ge=1, le=1000)] = DEFAULT_AUDIT_PAGE_SIZE,
        max_results: Annotated[int, Field(ge=1, le=1000)] = MAX_AUDIT_RESULTS,
    ):
        """Search and return audit events from the Audit API.

        Structured parameters are converted into filter parameters.
        Multiple IP's and Event Codes can be supplied.

        Example:
            ```python
            from psengine.audit import AuditMgr

            mgr = AuditMgr()
            events = mgr.search_logs(
                start_date="2026-12-01T13:30:00Z",
                end_date="2026-12-01T13:40:00Z",
                event_type="LoginMFA"
            )

            for e in events:
                print(e.activity_name, e.user.email_address, e.src_endpoint.ip)
                print(e.json())
            ```

        Endpoint:
            POST `/events/search`

        Raises:
            ValidationError: If any supplied parameter is of incorrect type or out of range.
            SearchFetchError: If API error occurs.
        """
        query_params = locals()
        query_params.pop('self')

        request_body = self._prepare_search_query(**query_params).json()
        self.log.info(f'Searching for Audit logs query: {request_body}, max_results: {max_results}')

        return self._search(
            request_body, max_results=max_results, results_per_page=results_per_page
        )

    @connection_exceptions(ignore_status_code=[], exception_to_raise=LogSearchError)
    def _search(self, data: dict, max_results: int, results_per_page: int) -> list[AuditEvent]:
        """Search for Audit Logs.

        Raises:
            LogSearchError: if a connection error occurs.
        """
        raw_events = self.audit_client.request_paged(
            'post',
            EP_AUDIT_EVENT_SEARCH,
            data=data,
            max_results=max_results,
            results_per_page=results_per_page,
        )
        return audit_events_adapter.validate_python(raw_events)

    @debug_call
    @validate_call
    def _prepare_search_query(
        self,
        start_date: str,
        end_date: str | None = None,
        event_type: ALLOWED_EVENT_TYPES | list[ALLOWED_EVENT_TYPES] | None = None,
        ip: str | list[str] | None = None,
        actor_email: str | None = None,
        user_email: str | None = None,
        results_per_page: int | None = DEFAULT_AUDIT_PAGE_SIZE,
        max_results: int | None = MAX_AUDIT_RESULTS,
    ) -> SearchIn:
        """Prepare search query for `/events/search` endpoint.

        See search() for parameter descriptions.

        Raises:
            ValidationError: if any supplied parameter is of incorrect type.

        Returns:
            SearchIn: Validated search query
        """
        params = {key: value for key, value in locals().items() if value and key != 'self'}

        query = {
            'limit': min(max_results, results_per_page),
        }

        if not event_type:
            query['event_code'] = list(get_args(ALLOWED_EVENT_TYPES))

        for arg, value in params.items():
            if arg in ['start_date', 'end_date']:
                field, iso_time = self._process_time_arg(arg, value)
                query[field] = iso_time
            elif arg in ['ip', 'event_code'] and isinstance(value, str):
                query[arg] = [value]
            else:
                query[arg] = value

        query = {
            key: value
            for key, value in query.items()
            if not ((isinstance(value, (dict, list))) and len(value) == 0)
        }

        return SearchIn.model_validate(query)

    def _process_time_arg(self, attr: str, value: str) -> tuple[str, str]:
        """Convert a relative time (e.g. '7d', '-3h') to an ISO date; pass anything else through.

        Args:
            attr (str): Argument name (`start_date`, `end_date`); Gets converted to `to` and `from`.
            value (str): Relative time or ISO time string.

        Returns:
            tuple[str, str]: Query field name (`from`, `to`), and ISO formatted date (`str`).
        """
        if attr == 'end_date':
            field = 'to'
        elif attr == 'start_date':
            field = 'from'
        else:
            field = attr.split('_')[0]

        if TimeHelpers.is_rel_time_valid(value):
            return field, TimeHelpers.rel_time_to_date(value) + ':00Z'
        return field, value

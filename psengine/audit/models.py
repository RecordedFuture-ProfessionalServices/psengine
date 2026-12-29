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

from datetime import datetime
from enum import Enum
from typing import Annotated, Literal

from pydantic import BeforeValidator, Field, TypeAdapter

from ..common_models import RFBaseModel
from ..helpers import Validators


class SearchIn(RFBaseModel):
    """Model for payload being sent to `/events/search` endpoint."""

    from_: str | None = Field(alias='from')
    to: str | None = None
    event_code: Annotated[list[str] | None, BeforeValidator(Validators.convert_str_to_list)] = None
    ip: Annotated[list[str] | None, BeforeValidator(Validators.convert_str_to_list)] = None
    actor_email: str | None = None
    user_email: str | None = None


class SeverityID(int, Enum):
    Unknown = 0
    Informational = 1
    Low = 2
    Medium = 3
    High = 4
    Critical = 5
    Fatal = 6
    Other = 99


class StatusID(int, Enum):
    Unknown = 0
    Success = 1
    Failure = 2
    Other = 99


class CategoryUID(int, Enum):
    Identity_Access_Management = 3


class Product(RFBaseModel):
    vendor_name: str
    name: str | None = None


class Metadata(RFBaseModel):
    version: str
    product: Product
    event_code: str
    uid: str
    logged_time: datetime
    tenant_uid: str


class User(RFBaseModel):
    uid: str
    email_address: str | None = Field(alias='email_addr')
    name: str | None = None


class Actor(RFBaseModel):
    user: User


class Endpoint(RFBaseModel):
    ip: str


class HttpRequest(RFBaseModel):
    user_agent: str


class AuditEvent(RFBaseModel):
    """Base class for Audit Events."""
    activity_id: int = 0
    activity_name: str | None = None
    category_uid: CategoryUID
    category_name: str
    class_uid: str
    class_name: str
    type_uid: int
    type_name: str
    severity_id: SeverityID
    status_id: StatusID
    status: str
    time: datetime
    metadata: Metadata
    actor: Actor
    src_endpoint: Endpoint | None = None
    http_request: HttpRequest | None = None


class Authentication(AuditEvent):
    class_uid: Literal[3002]
    user: User
    is_mfa: bool | None = False


class UserManagement(AuditEvent):
    class_uid: Literal[3007]
    user: User


AuditEvent = Annotated[Authentication | UserManagement, Field(discriminator='class_uid')]
audit_events_adapter = TypeAdapter(list[AuditEvent])

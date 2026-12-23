#################################### TERMS OF USE ###########################################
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
import os
import re
from copy import deepcopy
from pathlib import Path
from typing import Annotated

from pydantic import Field, Secret, ValidationInfo, field_validator, validate_call
from pydantic_settings import (
    BaseSettings,
    DotEnvSettingsSource,
    EnvSettingsSource,
    JsonConfigSettingsSource,
    PydanticBaseSettingsSource,
    SettingsConfigDict,
    TomlConfigSettingsSource,
)
from typing_extensions import Doc

from ..constants import (
    ASI_TOKEN_ENV_VAR,
    ASI_TOKEN_VALIDATION_REGEX,
    AUDIT_TOKEN_ENV_VAR,
    AUDIT_TOKEN_VALIDATION_REGEX,
    BACKOFF_FACTOR,
    POOL_MAX_SIZE,
    REQUEST_TIMEOUT,
    RETRY_TOTAL,
    RF_TOKEN_ENV_VAR,
    RF_TOKEN_VALIDATION_REGEX,
    ROOT_DIR,
    SANDBOX_TOKEN_ENV_VAR,
    SANDBOX_TOKEN_VALIDATION_REGEX,
    SSL_VERIFY,
    STATUS_FORCELIST,
)
from ..helpers import OSHelpers
from .errors import ConfigFileError

PLAT_REGEX = r'^([A-Z]|[a-z])+(\/\d+)?((\.\d+)*?)$'
APP_ID_REGEX = r'^\S+\/\d+((\.\d+)*?)$'

TOKEN_CONFIG = {
    'rf_token': (RF_TOKEN_ENV_VAR, RF_TOKEN_VALIDATION_REGEX, 'Recorded Future'),
    'asi_token': (
        ASI_TOKEN_ENV_VAR,
        ASI_TOKEN_VALIDATION_REGEX,
        'Recorded Future Attack Surface Intelligence',
    ),
    'sandbox_token': (
        SANDBOX_TOKEN_ENV_VAR,
        SANDBOX_TOKEN_VALIDATION_REGEX,
        'Recorded Future Sandbox',
    ),
    'audit_token': (AUDIT_TOKEN_ENV_VAR, AUDIT_TOKEN_VALIDATION_REGEX, 'Recorded Future Audit Log'),
}


class RFToken(Secret[str]):
    """Recorded Future token mask."""

    def _display(self) -> str:
        return '********' + self.get_secret_value()[-4:]


class ConfigModel(BaseSettings):
    """Global configuration settings.

    This class is used to store global configuration settings for the application.

    Supports configuration files with `.toml`, `.json`, and `.env` extensions.

    Regular expression validation:
        - `app_id` must be `<str>/<int>[.<int>][.<int>]`. Example `get-alerts/1.0.0`
        - `platform_id` must be `<str>/[<int>][.<int>][.<int>]`. Example `Splunk/1.1.1`

    Example:
        Initialize the `Config` with a file path:
        ```python
        from psengine.config import Config, get_config
        Config.init(config_path=<filepath>)

        config = get_config()
        ```

        Initialize the `Config` from Python itself:
        ```python
        from psengine.config import Config, get_config
        Config.init(my_setting='example', my_second_setting='example2')

        config = get_config()
        config.my_setting
        ```
    """

    config_path: str | Path | None = None
    model_config = SettingsConfigDict(arbitrary_types_allowed=True, extra='allow', frozen=True)

    platform_id: str | None = Field(default=None, pattern=PLAT_REGEX, examples=['Splunk/8.0.0'])
    app_id: str | None = Field(default=None, pattern=APP_ID_REGEX, examples=['get-alerts/1.0.0'])
    rf_token: RFToken | None = Field(default=os.environ.get(RF_TOKEN_ENV_VAR, ''))
    asi_token: RFToken | None = Field(default=os.environ.get(ASI_TOKEN_ENV_VAR, ''))
    sandbox_token: RFToken | None = Field(default=os.environ.get(SANDBOX_TOKEN_ENV_VAR, ''))
    audit_token: RFToken | None = Field(default=os.environ.get(AUDIT_TOKEN_ENV_VAR, ''))
    http_proxy: str | None = None
    https_proxy: str | None = None
    client_ssl_verify: bool | None = SSL_VERIFY
    client_basic_auth: tuple[str, str] | None = None
    client_cert: str | tuple[str, str] | None = None
    client_timeout: int | None = REQUEST_TIMEOUT
    client_retries: int | None = RETRY_TOTAL
    client_backoff_factor: int | None = BACKOFF_FACTOR
    client_status_forcelist: list[int] | None = STATUS_FORCELIST
    client_pool_max_size: int | None = POOL_MAX_SIZE

    @classmethod
    def settings_customise_sources(
        cls,
        settings_cls: Annotated[type[BaseSettings], Doc('The settings class.')],
        init_settings: Annotated[PydanticBaseSettingsSource, Doc('Initial settings source.')],
        env_settings: Annotated[
            PydanticBaseSettingsSource, Doc('Environment variable settings source.')
        ],
        dotenv_settings: Annotated[PydanticBaseSettingsSource, Doc('.env file settings source.')],
        file_secret_settings: Annotated[
            PydanticBaseSettingsSource, Doc('Secrets file settings source.')
        ],
    ) -> Annotated[
        tuple[PydanticBaseSettingsSource, ...],
        Doc('Tuple of settings sources in order of priority.'),
    ]:
        """Set config file sources correctly for `Config`.

        If a value is specified for the same settings field in multiple places, the selected value
        is determined by the following priority (from highest to lowest):

        1. Arguments passed to the `Config` class initializer (`Config.init`)
        2. Environment variables
        3. Config file specified in the `config_path` field
        4. Variables loaded from the secrets directory
        5. Default values defined in the `Config` model
        """
        env_settings = EnvSettingsSource(settings_cls, env_prefix='RF_', env_nested_delimiter='__')
        sources = [
            init_settings,
            env_settings,
            dotenv_settings,
            file_secret_settings,
        ]

        if config := init_settings.init_kwargs.get('config_path'):
            config = config if isinstance(config, str) else config.as_posix()
            if config.endswith('.toml'):
                sources.insert(2, TomlConfigSettingsSource(settings_cls, Path(config)))
            elif config.endswith('.json'):
                sources.insert(2, JsonConfigSettingsSource(settings_cls, Path(config)))
            elif config.endswith('.env'):
                sources.insert(
                    2,
                    DotEnvSettingsSource(
                        settings_cls,
                        env_file=Path(config),
                        env_nested_delimiter='.',
                        env_prefix='RF_',
                    ),
                )
            else:
                raise ValueError('The config file extension must be .toml or .json or .env')
        return tuple(sources)

    @field_validator('rf_token', 'asi_token', 'sandbox_token', mode='before')
    @classmethod
    def validate_token(
        cls,
        token: Annotated[str, Doc('API token value.')],
        info: ValidationInfo,
    ) -> Annotated[str, Doc('Validated token.')]:
        """Validate a Recorded Future API token (`rf_token`, `asi_token`, or `sandbox_token`).

        Raises:
            ValueError: When the token does not match the expected format for its field.
        """
        env_var, regex, label = TOKEN_CONFIG[info.field_name]
        token = token or os.environ.get(env_var)
        if not token:
            # Edge case: when RF_RF_TOKEN env var is set, it is used and RF_TOKEN is ignored
            # So we check if RF_TOKEN is set and validate it
            return ''
        if not re.fullmatch(regex, token):
            raise ValueError(f'Invalid {label} API token. Must match regex {regex}')

        return token

    @validate_call
    def save_config(
        self,
        directory: Annotated[str | Path, Doc('The directory to save the config file into.')] = Path(
            ROOT_DIR
        )
        / 'config',
        file: Annotated[str | Path, Doc('The name of the config file.')] = 'config.json',
    ):
        """Write the current values in `Config` to the specified file as JSON.

        If the file already exists, its content will be overwritten.
        The config will be saved to `<project_directory>/config/config.json`.
        """
        directory = Path(directory)
        log = logging.getLogger(__name__)
        data = self.model_dump_json(
            exclude=['rf_token', 'asi_token', 'sandbox_token', 'audit_token'], indent=4
        )
        OSHelpers.mkdir(directory)
        config_path = directory / file
        log.info(f'Saving config in {config_path.as_posix()}')

        with config_path.open('w') as f:
            f.write(data)


class Config:
    """Singleton class to manage `Config` instances.

    Note:
        The config is **read only**. Once initialized, attributes cannot be changed unless you
        initialize the config with new values.
    """

    _instance = None

    @classmethod
    def _get_instance(cls) -> ConfigModel | None:
        """Get instance of `Config`.

        `get_config()` should be used instead of calling this method directly
        """
        if not cls._instance:
            cls._instance = ConfigModel()

        return cls._instance

    @classmethod
    def reset_instance(cls):
        """Method used for testing to clear up the previous instances of `Config`."""
        cls._instance = None

    @classmethod
    def init(cls, config_class=ConfigModel, **kwargs):
        """Initialize Config instance.

        Call directly on class `Config.init(config_path=<filepath>)`

        Args:
            config_class (ConfigModel): ConfigModel class.
            config_path (str): Path to the config file.
            platform_id (str): Name & version of the tool this integrates with, example: ES/8.0.0.
            app_id (str): Name & version of the integration itself, example: get-alerts/1.0.0.
            rf_token (str): Recorded Future API token.
            asi_token (str): Recorded Future Attack Surface Intelligence API token.
            sandbox_token (str): Recorded Future Sandbox API token.
            http_proxy (str): HTTP proxy.
            https_proxy (str): HTTPS proxy.
            client_ssl_verify (bool): SSL verification. Default is True.
            client_basic_auth (tuple): Basic auth credentials.
            client_cert (str or tuple): Client certificate.
            client_timeout (int): Request timeout. Default is 120.
            client_retries (int): Request retries. Default is 5.
            client_backoff_factor (int): Request backoff factor. Default is 1.
            client_status_forcelist (list): Request status forcelist. Default is `[502, 503, 504]`.
            client_pool_max_size (int): Request pool max size. Default is 120.
            kwargs (dict): Additional arguments.

        """
        config_path = kwargs.get('config_path')
        if config_path and not Path(config_path).exists():
            raise ConfigFileError(f'File {config_path} does not exists.')

        log = logging.getLogger(__name__)
        cls._instance = config_class(**kwargs)
        gc = cls._instance

        config = deepcopy(gc.model_dump())
        config.update(gc.model_extra)
        log.info(f'Configuration Settings: {config}')


def get_config():
    """Return an instance of `Config`.

    Use this instead of initializing Config directly, so that the same instance is used.
    """
    return Config._get_instance()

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
from os import environ

###############################################################################
# API Version
###############################################################################
API_VERSION = 'v2'

###############################################################################
# API Base URLs
###############################################################################
BASE_URL = environ.get('RF_BASE_URL') or 'https://api.recordedfuture.com'
CONNECT_API_BASE_URL = BASE_URL + '/' + API_VERSION

###############################################################################
# Classic Alerts Endpoints V2
###############################################################################
EP_CLASSIC_ALERTS_V2 = BASE_URL + '/v2'
EP_CLASSIC_ALERTS_RULES = EP_CLASSIC_ALERTS_V2 + '/alert/rule'
EP_CLASSIC_ALERTS_UPDATE = EP_CLASSIC_ALERTS_V2 + '/alert/update'

###############################################################################
# Classic Alerts Endpoints V3
###############################################################################
EP_CLASSIC_ALERTS_V3 = BASE_URL + '/v3'
EP_CLASSIC_ALERTS_SEARCH = EP_CLASSIC_ALERTS_V3 + '/alerts/'
EP_CLASSIC_ALERTS_HITS = EP_CLASSIC_ALERTS_V3 + '/alerts/hits'
EP_CLASSIC_ALERTS_IMAGE = EP_CLASSIC_ALERTS_V3 + '/alerts/image'
EP_CLASSIC_ALERTS_ID = EP_CLASSIC_ALERTS_V3 + '/alerts/{}'

###############################################################################
# Fusion Endpoints
###############################################################################
EP_RISKLIST = f'{BASE_URL}/{API_VERSION}/' + '{}/risklist'
EP_FUSION_FILES = CONNECT_API_BASE_URL + '/fusion/files'

EP_FUSION_FILES_V3 = f'{BASE_URL}/fusion/v3/files/'
EP_FUSION_DIR_V3 = f'{BASE_URL}/fusion/v3/files/directory/'

###############################################################################
# Playbook Alert Endpoints
###############################################################################
EP_PLAYBOOK_ALERT = BASE_URL + '/playbook-alert'
EP_PLAYBOOK_ALERT_SEARCH = EP_PLAYBOOK_ALERT + '/search'
EP_PLAYBOOK_ALERT_COMMON = EP_PLAYBOOK_ALERT + '/common'
EP_PLAYBOOK_ALERT_CODE_REPO_LEAKAGE = EP_PLAYBOOK_ALERT + '/code_repo_leakage'
EP_PLAYBOOK_ALERT_COMPROMISED_BANK_CHECKS = EP_PLAYBOOK_ALERT + '/compromised_bank_checks'
EP_PLAYBOOK_ALERT_CYBER_VULNERABILITY = EP_PLAYBOOK_ALERT + '/vulnerability'
EP_PLAYBOOK_ALERT_DOMAIN_ABUSE = EP_PLAYBOOK_ALERT + '/domain_abuse'
EP_PLAYBOOK_ALERT_GEOPOLITICS_FACILITY = EP_PLAYBOOK_ALERT + '/geopolitics_facility'
EP_PLAYBOOK_ALERT_IDENTITY_NOVEL_EXPOSURES = EP_PLAYBOOK_ALERT + '/identity_novel_exposures'
EP_PLAYBOOK_ALERT_MALICIOUS_SITES = EP_PLAYBOOK_ALERT + '/malicious_sites'
EP_PLAYBOOK_ALERT_MALICIOUS_SITES_CREATE = EP_PLAYBOOK_ALERT_MALICIOUS_SITES + '/create'
EP_PLAYBOOK_ALERT_THIRD_PARTY_RISK = EP_PLAYBOOK_ALERT + '/third_party_risk'
EP_PLAYBOOK_ALERT_MALWARE_REPORT = EP_PLAYBOOK_ALERT + '/malware_report'
EP_PLAYBOOK_ALERT_DARK_WEB_BRAND = EP_PLAYBOOK_ALERT + '/dark_web_brand'
EP_PLAYBOOK_ALERT_SOCIAL_MEDIA_IMPERSONATION = EP_PLAYBOOK_ALERT + '/social_media_impersonation'

###############################################################################
# Entity Match Endpoint
###############################################################################
EP_ENTITY_MATCH = BASE_URL + '/entity-match/match'
EP_ENTITY_LOOKUP = BASE_URL + '/entity-match/entity/{}'

###############################################################################
# List API Endpoints
###############################################################################
EP_LIST = BASE_URL + '/list'
EP_CREATE_LIST = EP_LIST + '/create'
EP_SEARCH_LIST = EP_LIST + '/search'
EP_LIST_ENTITIES_WITH_TAGS = EP_LIST + '/{}/entitiesWithTags'
EP_LIST_ENTITY_TAGS = EP_LIST + '/{}/entity/tags'

###############################################################################
# SOAR Endpoints
###############################################################################
EP_SOAR_ENRICHMENT = BASE_URL + '/soar/v3/enrichment'

###############################################################################
# Detection Rules API Endpoints
###############################################################################
EP_DETECTION_RULES = BASE_URL + '/detection-rule/search'

###############################################################################
# Collective Insights API Endpoints
###############################################################################
EP_COLLECTIVE_INSIGHTS = BASE_URL + '/collective-insights'
EP_COLLECTIVE_INSIGHTS_DETECTIONS = EP_COLLECTIVE_INSIGHTS + '/detections'
EP_COLLECTIVE_INSIGHTS_SEARCH = EP_COLLECTIVE_INSIGHTS + '/search'

###############################################################################
# Analyst Notes API Endpoints
###############################################################################
EP_ANALYST_NOTE = BASE_URL + '/analyst-note/'
EP_ANALYST_NOTE_SEARCH = EP_ANALYST_NOTE + 'search'
EP_ANALYST_NOTE_LOOKUP = EP_ANALYST_NOTE + 'lookup/{}'
EP_ANALYST_NOTE_PREVIEW = EP_ANALYST_NOTE + 'preview'
EP_ANALYST_NOTE_PUBLISH = EP_ANALYST_NOTE + 'publish'
EP_ANALYST_NOTE_DELETE = EP_ANALYST_NOTE + 'delete/{}'
EP_ANALYST_NOTE_ATTACHMENT = EP_ANALYST_NOTE + 'attachment/{}'

###############################################################################
# Identity API Endpoints
###############################################################################
EP_IDENTITY = BASE_URL + '/identity/'
EP_IDENTITY_DETECTIONS = EP_IDENTITY + 'detections'
EP_IDENTITY_INCIDENT_REPORT = EP_IDENTITY + 'incident/report'
EP_IDENTITY_HOSTNAME_LOOKUP = EP_IDENTITY + 'hostname/lookup'
EP_IDENTITY_PASSWORD_LOOKUP = EP_IDENTITY + 'password/lookup'
EP_IDENTITY_IP_LOOKUP = EP_IDENTITY + 'ip/lookup'
EP_IDENTITY_CREDENTIALS_SEARCH = EP_IDENTITY + 'credentials/search'
EP_IDENTITY_CREDENTIALS_LOOKUP = EP_IDENTITY + 'credentials/lookup'
EP_IDENTITY_DUMP_SEARCH = EP_IDENTITY + 'metadata/dump/search'

###############################################################################
# Malware Intelligence API Endpoints
###############################################################################
EP_MALWARE_INTELLIGENCE = BASE_URL + '/malware-intelligence/v1/'
EP_MALWARE_INTEL_REPORTS = EP_MALWARE_INTELLIGENCE + 'reports'
EP_AUTO_YARA = EP_MALWARE_INTELLIGENCE + 'auto-yara/'
EP_AUTO_YARA_JOBS = EP_AUTO_YARA + 'jobs'
EP_AUTO_YARA_JOB_ID = EP_AUTO_YARA_JOBS + '/{}'
EP_AUTO_YARA_JOB_ID_RETRY = EP_AUTO_YARA_JOB_ID + '/retry'
EP_AUTO_YARA_JOBS_EDIT = EP_AUTO_YARA_JOBS + '/edit'
EP_AUTO_SIGMA = EP_MALWARE_INTELLIGENCE + 'auto-sigma/'
EP_AUTO_SIGMA_JOBS = EP_AUTO_SIGMA + 'jobs'
EP_AUTO_SIGMA_GET_JOBS = EP_AUTO_SIGMA + 'get_jobs'
EP_AUTO_SIGMA_JOB_ID = EP_AUTO_SIGMA_JOBS + '/{}'
EP_AUTO_SIGMA_JOB_ID_RULE_ID = EP_AUTO_SIGMA_JOB_ID + '/{}'
EP_AUTO_SIGMA_JOB_ID_RETRY = EP_AUTO_SIGMA_JOB_ID + '/retry'

###############################################################################
# Risk History API Endpoints
###############################################################################
EP_RISK_HISTORY_BASE = BASE_URL + '/risk'
EP_RISK_HISTORY = EP_RISK_HISTORY_BASE + '/history'

###############################################################################
# Risk Rules API Endpoints
###############################################################################
EP_RISK_RULES = CONNECT_API_BASE_URL + '/{}/riskrules'

###############################################################################
# Links API Endpoints
###############################################################################
LINKS_BASE_URL = f'{BASE_URL}/links'
LINKS_METADATA_URL = f'{LINKS_BASE_URL}/metadata'
EP_LINKS_SEARCH = f'{LINKS_BASE_URL}/search'
EP_LINKS_METADATA_SECTIONS = f'{LINKS_METADATA_URL}/sections'
EP_LINKS_METADATA_EVENTS = f'{LINKS_METADATA_URL}/events'
EP_LINKS_METADATA_ENTITIES = f'{LINKS_METADATA_URL}/entities'

################################################################################
# Attack Surface Intelligence API Endpoints
################################################################################
EP_ASI_BASE = 'https://api.securitytrails.com' + '/' + API_VERSION
EP_ASI_PROJECTS = EP_ASI_BASE + '/projects'
EP_ASI_ASSETS = f'{EP_ASI_PROJECTS}/{{}}/assets'
EP_ASI_ASSET = f'{EP_ASI_ASSETS}/{{}}'
EP_ASI_ASSET_EXPOSURES = f'{EP_ASI_ASSETS}/{{}}/exposures'
EP_ASI_ASSETS_SEARCH = f'{EP_ASI_ASSETS}/_search'
EP_ASI_EXPOSURES = f'{EP_ASI_PROJECTS}/{{}}/exposures'
EP_ASI_EXPOSURES_BY_SIGNATURE = f'{EP_ASI_EXPOSURES}/{{}}'

###############################################################################
# Recorded Future Sandbox API Base URLs and Endpoints
###############################################################################
SANDBOX_API_VERSION = 'v0'

# Sandbox base URLs by region
SANDBOX_BASE_URLS = {
    'eu': 'https://sandbox.recordedfuture.com/api/' + SANDBOX_API_VERSION,
    'usa': 'https://us-sandbox.recordedfuture.com/api/' + SANDBOX_API_VERSION,
    'apj': 'https://apj-sandbox.recordedfuture.com/api/' + SANDBOX_API_VERSION,
    'public': 'https://tria.ge/api/' + SANDBOX_API_VERSION,
    'private': 'https://private.tria.ge/api/' + SANDBOX_API_VERSION,
}

# Sandbox Sample Endpoints (using {base_url} as placeholder)
EP_SANDBOX_SAMPLES = '{base_url}/samples'
EP_SANDBOX_SAMPLES_ID = '{base_url}/samples/{sample_id}'
EP_SANDBOX_SAMPLES_DOWNLOAD = '{base_url}/samples/{sample_id}/sample'
EP_SANDBOX_SAMPLES_SUMMARY = '{base_url}/samples/{sample_id}/summary'
EP_SANDBOX_SAMPLES_STATIC_REPORT = '{base_url}/samples/{sample_id}/reports/static'
EP_SANDBOX_SAMPLES_OVERVIEW = '{base_url}/samples/{sample_id}/overview.json'
EP_SANDBOX_SAMPLES_BEHAVIORAL = '{base_url}/samples/{sample_id}/{task_id}/report_triage.json'
EP_SANDBOX_SAMPLES_PROFILE = '{base_url}/samples/{sample_id}/profile'
EP_SANDBOX_SEARCH = '{base_url}/search'
EP_SANDBOX_PROFILES = '{base_url}/profiles'
EP_SANDBOX_PROFILES_ID = '{base_url}/profiles/{profile_id}'

################################################################################
# Threat Map API Endpoints
################################################################################
EP_THREAT_MAPS_BASE = BASE_URL + '/threat'
EP_THREAT_MAPS_LIST = EP_THREAT_MAPS_BASE + '/maps'
EP_THREAT_MAP = EP_THREAT_MAPS_BASE + '/map/{}'
EP_THREAT_MAP_ORG = EP_THREAT_MAPS_BASE + '/map/{}/{}'
EP_ACTOR_SEARCH = EP_THREAT_MAPS_BASE + '/actor/search'
EP_CATEGORIES = EP_THREAT_MAPS_BASE + '/{}/categories'

################################################################################
# Recorded Future Audit API
################################################################################

AUDIT_BASE_URL = BASE_URL + '/audit/iam/v1'
EP_AUDIT_EVENT_SEARCH = AUDIT_BASE_URL + '/events/search'

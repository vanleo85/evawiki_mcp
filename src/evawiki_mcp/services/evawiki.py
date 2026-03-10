from evawiki_client import DefaultApi
from fastmcp.server.dependencies import get_http_headers
from evawiki_client.api_client import ApiClient
from evawiki_client.configuration import Configuration
from evawiki_mcp.services.config import app_settings

def get_api_client() -> DefaultApi:
    """Get configured API client for EvaWiki.

    Reads headers from configuration, validates required headers,
    fetches access token, and returns configured API client.

    Returns:

        ApiClient: Configured API client instance.

    Raises:
        ValueError: If required headers are missing.

    """
    headers = get_http_headers()
    endpoint = (headers.get("evawiki-endpoint") or app_settings.evawiki_endpoint).rstrip("/")
    token = headers.get("evawiki-token") or app_settings.evawiki_token

    errors = []
    if not endpoint:
        errors.append("evawiki-endpoint")
    if not token:
        errors.append("evawiki-token")
    if errors:
        raise ValueError("Operation requires the following headers to be set: " + ", ".join(errors))

    configuration = Configuration(host=endpoint, access_token=token)
    return DefaultApi(ApiClient(configuration))


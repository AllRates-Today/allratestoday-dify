from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from allratestoday_api import AllRatesTodayError, fetch


class AllRatesTodayProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        try:
            fetch("/usage", credentials.get("api_key"))
        except AllRatesTodayError as exc:
            raise ToolProviderCredentialValidationError(str(exc)) from exc

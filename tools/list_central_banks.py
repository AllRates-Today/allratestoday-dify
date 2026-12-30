from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from allratestoday_api import AllRatesTodayError, fetch

FIELDS = ("code", "name", "country", "home_ccy", "kind", "latest_date", "source_url")


class ListCentralBanksTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        search = str(tool_parameters.get("search") or "").strip().lower()
        try:
            body = fetch("/central-banks", self.runtime.credentials.get("api_key"))
        except AllRatesTodayError as exc:
            yield self.create_text_message(f"Error: {exc}")
            return

        banks = [
            {field: bank.get(field) for field in FIELDS}
            for bank in body.get("banks", [])
            if not search
            or any(
                search in str(bank.get(field) or "").lower()
                for field in ("code", "name", "country", "home_ccy")
            )
        ]
        if banks:
            text = "\n".join(
                f"{b['code']}: {b['name']} ({b['country']}, {b['home_ccy']})" for b in banks
            )
        else:
            text = f"No central bank or authority matches '{search}'."
        yield self.create_text_message(text)
        yield self.create_json_message({"count": len(banks), "banks": banks})

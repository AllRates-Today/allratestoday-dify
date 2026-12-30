from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from allratestoday_api import AllRatesTodayError, bank_code, currency, fetch


class GetCentralBankRateTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        try:
            bank = bank_code(tool_parameters.get("bank"))
            source = tool_parameters.get("source")
            target = tool_parameters.get("target")
            params = None
            if source or target:
                if not (source and target):
                    raise AllRatesTodayError(
                        "Give both currencies for one pair, or neither for the full table."
                    )
                params = {
                    "source": currency(source, "From currency"),
                    "target": currency(target, "To currency"),
                }
            table = fetch(
                f"/central-bank/{bank}/latest", self.runtime.credentials.get("api_key"), params
            )
        except AllRatesTodayError as exc:
            yield self.create_text_message(f"Error: {exc}")
            return

        name, day = table.get("name"), table.get("rate_date")
        if params:
            text = f"{name}, {day}: 1 {params['source']} = {table.get('rate')} {params['target']}"
            if table.get("derived"):
                text += " (calculated from the bank's official rates)"
        else:
            lines = [
                f"1 {r['base']} = {r['value']} {r['quote']} ({r['type']})"
                for r in table.get("rates", [])
            ]
            text = "\n".join([f"{name}, {day}:", *lines])
        yield self.create_text_message(text)
        yield self.create_json_message(table)

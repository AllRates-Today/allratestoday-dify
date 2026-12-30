import math
from collections.abc import Generator
from decimal import Decimal
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from allratestoday_api import AllRatesTodayError, currency, fetch


class ConvertCurrencyTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        try:
            source = currency(tool_parameters.get("source"), "From currency")
            target = currency(tool_parameters.get("target"), "To currency")
            raw = tool_parameters.get("amount")
            try:
                amount = float(1 if raw is None or raw == "" else raw)
            except (TypeError, ValueError):
                raise AllRatesTodayError("Amount must be a number.") from None
            if not math.isfinite(amount) or amount < 0:
                raise AllRatesTodayError("Amount must be zero or more.")
            rows = fetch(
                "/rates",
                self.runtime.credentials.get("api_key"),
                {"source": source, "target": target},
            )
            if not isinstance(rows, list) or not rows or not rows[0].get("rate"):
                raise AllRatesTodayError(f"No rate found for {source} to {target}.")
        except AllRatesTodayError as exc:
            yield self.create_text_message(f"Error: {exc}")
            return

        rate = rows[0]["rate"]
        converted = float(Decimal(str(amount)) * Decimal(str(rate)))
        result = {
            "source": source,
            "target": target,
            "amount": amount,
            "rate": rate,
            "converted": converted,
            "time": rows[0].get("time"),
        }
        yield self.create_text_message(
            f"{amount:g} {source} = {converted:.10g} {target} "
            f"(mid-market rate {rate}, {result['time']})"
        )
        yield self.create_json_message(result)

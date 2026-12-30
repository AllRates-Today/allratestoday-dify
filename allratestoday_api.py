"""Small client for the AllRatesToday API."""

import re
from typing import Any

import requests

BASE_URL = "https://allratestoday.com/api/v1"
TIMEOUT = 20


class AllRatesTodayError(Exception):
    """An error with a message that is safe to show to the user."""


def currency(value: Any, label: str) -> str:
    code = str(value or "").strip().upper()
    if not re.fullmatch(r"[A-Z]{3}", code):
        raise AllRatesTodayError(f"{label} must be a three-letter currency code such as USD.")
    return code


def bank_code(value: Any) -> str:
    code = str(value or "").strip().lower()
    if not re.fullmatch(r"[a-z0-9]+", code):
        raise AllRatesTodayError(
            "Bank must be a code such as ecb or rbi. Use List Central Banks to find it."
        )
    return code


def fetch(path: str, api_key: Any, params: dict[str, str] | None = None) -> Any:
    key = str(api_key or "").strip()
    if not key:
        raise AllRatesTodayError("The AllRatesToday API key is missing.")
    try:
        response = requests.get(
            f"{BASE_URL}{path}",
            params=params,
            headers={"Authorization": f"Bearer {key}", "Accept": "application/json"},
            timeout=TIMEOUT,
        )
    except requests.Timeout:
        raise AllRatesTodayError("AllRatesToday did not answer in time.") from None
    except (requests.RequestException, ValueError):
        # Not the original error: it can hold request details.
        raise AllRatesTodayError("Could not reach AllRatesToday.") from None

    try:
        body = response.json()
    except ValueError:
        body = None
    if response.ok and body is not None:
        return body
    if response.status_code == 401:
        raise AllRatesTodayError("AllRatesToday rejected the API key.")
    if response.status_code == 429:
        raise AllRatesTodayError("The AllRatesToday request limit is reached. Try again later.")
    if path == "/rates" and response.status_code == 400:
        raise AllRatesTodayError("No rate found. Check the two currency codes.")
    detail = body.get("error") if isinstance(body, dict) else None
    raise AllRatesTodayError(
        str(detail) if detail else f"AllRatesToday returned HTTP {response.status_code}."
    )

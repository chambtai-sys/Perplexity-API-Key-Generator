"""Minimal client for the official Perplexity API, using the user's own key.

Network access is injectable (``transport``) so tests run fully mocked.
No key is ever generated here; requests are authenticated with the key the
user obtained from Perplexity's own console.
"""
from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from typing import Callable

API_BASE = "https://api.perplexity.ai"
AGENT_ENDPOINT = f"{API_BASE}/v1/agent"
DEFAULT_MODEL = "perplexity/sonar"

# transport(url, headers, payload_dict, timeout) -> (status, response_dict)
Transport = Callable[[str, dict, dict, float], tuple[int, dict]]


class PerplexityError(Exception):
    def __init__(self, message: str, status: int | None = None):
        super().__init__(message)
        self.status = status


@dataclass
class ChatResult:
    text: str
    model: str = DEFAULT_MODEL
    usage: dict = field(default_factory=dict)
    citations: list = field(default_factory=list)
    mock: bool = False


def _urllib_transport(url: str, headers: dict, payload: dict, timeout: float) -> tuple[int, dict]:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={**headers, "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 (fixed official host)
            return resp.status, json.loads(resp.read().decode("utf-8") or "{}")
    except urllib.error.HTTPError as e:
        try:
            body = json.loads(e.read().decode("utf-8") or "{}")
        except Exception:
            body = {}
        return e.code, body


def extract_text(data: dict) -> str:
    """Extract answer text from Agent/Responses or legacy chat-completions shapes."""
    if isinstance(data.get("output_text"), str) and data["output_text"]:
        return data["output_text"]
    for item in data.get("output") or []:
        for part in (item or {}).get("content") or []:
            if isinstance(part, dict) and part.get("text"):
                return str(part["text"])
    choices = data.get("choices") or []
    if choices:
        msg = (choices[0] or {}).get("message") or {}
        if msg.get("content"):
            return str(msg["content"])
    return ""


class PerplexityClient:
    def __init__(self, api_key: str, transport: Transport | None = None,
                 endpoint: str = AGENT_ENDPOINT, timeout: float = 30.0):
        if not api_key:
            raise PerplexityError("no API key: set PERPLEXITY_API_KEY to your own official key")
        self._api_key = api_key
        self._transport = transport or _urllib_transport
        self.endpoint = endpoint
        self.timeout = timeout

    def chat(self, prompt: str, model: str = DEFAULT_MODEL) -> ChatResult:
        if not prompt.strip():
            raise PerplexityError("prompt is empty")
        headers = {"Authorization": f"Bearer {self._api_key}"}
        payload = {"model": model, "input": prompt}
        try:
            status, data = self._transport(self.endpoint, headers, payload, self.timeout)
        except PerplexityError:
            raise
        except Exception as e:  # network/DNS/timeout -- never leak the key
            raise PerplexityError(f"network error contacting Perplexity API: {e}") from None
        if status == 401:
            raise PerplexityError("401 Unauthorized: Perplexity rejected this key "
                                  "(not issued, revoked, or mistyped)", status)
        if status == 402:
            raise PerplexityError("402 Payment Required: key recognised but the "
                                  "project needs API credits", status)
        if status >= 400:
            detail = ""
            err = data.get("error") if isinstance(data, dict) else None
            if isinstance(err, dict):
                detail = str(err.get("message") or "")
            raise PerplexityError(f"Perplexity API error {status}" + (f": {detail}" if detail else ""), status)
        text = extract_text(data)
        if not text:
            raise PerplexityError("Perplexity API returned no answer text", status)
        return ChatResult(text=text, model=str(data.get("model") or model),
                          usage=data.get("usage") or {},
                          citations=data.get("citations") or [])

    def test_connection(self) -> ChatResult:
        """One minimal real request proving the user's key works (costs credits)."""
        return self.chat("Reply with the single word: ok")


def mock_chat(prompt: str, model: str = DEFAULT_MODEL) -> ChatResult:
    """Offline demo answer. No network, no key, clearly labelled as mock."""
    return ChatResult(
        text=f"[mock mode -- no API call was made] You asked: {prompt.strip()}",
        model=model, usage={"mock": True}, mock=True,
    )

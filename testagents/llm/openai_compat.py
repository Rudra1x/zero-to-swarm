"""
One client for DeepSeek AND any other "OpenAI-compatible" API.

LESSON: "OpenAI-compatible"
  Most providers (DeepSeek, OpenAI, Groq, Together, OpenRouter, local Ollama/vLLM)
  accept the same HTTP request shape:  POST {base_url}/chat/completions
  So one client, configured with a different base_url + api_key + model, covers them all.

We deliberately use plain `httpx` (raw HTTP) instead of a vendor SDK, so you can
see EXACTLY what goes over the wire. Nothing is hidden.
"""
from __future__ import annotations

import json
import os
from typing import Any, Dict, List, Optional

import httpx

from .base import LLMClient, LLMResponse, ToolCall, Usage


class OpenAICompatClient(LLMClient):
    def __init__(self, api_key: str, base_url: str, model: str, timeout: float = 120.0):
        if not api_key:
            raise ValueError("Missing API key. Did you copy .env.example to .env and fill it in?")
        self.model = model
        self.base_url = base_url.rstrip("/")
        self._http = httpx.Client(
            timeout=timeout,
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        )

    @classmethod
    def from_env(cls, prefix: str = "DEEPSEEK") -> "OpenAICompatClient":
        """Build a client from env vars like DEEPSEEK_API_KEY / DEEPSEEK_BASE_URL / DEEPSEEK_MODEL."""
        return cls(
            api_key=os.getenv(f"{prefix}_API_KEY", ""),
            base_url=os.getenv(f"{prefix}_BASE_URL", "https://api.deepseek.com"),
            model=os.getenv(f"{prefix}_MODEL", "deepseek-chat"),
        )

    def chat(
        self,
        messages: List[Dict[str, Any]],
        tools: Optional[List[Dict[str, Any]]] = None,
        temperature: float = 0.2,
    ) -> LLMResponse:
        # 1) Build the request body. This is the entire "protocol" of talking to an LLM.
        body: Dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
        }
        if tools:
            body["tools"] = tools  # JSON-schema descriptions of tools the model MAY call

        # 2) Send it.
        resp = self._http.post(f"{self.base_url}/chat/completions", json=body)
        if resp.status_code >= 400:
            raise RuntimeError(f"LLM API error {resp.status_code}: {resp.text[:500]}")
        data = resp.json()

        # 3) Parse the answer. The model's reply lives in choices[0].message
        msg = data["choices"][0]["message"]

        tool_calls: List[ToolCall] = []
        for tc in msg.get("tool_calls") or []:
            # NOTE: arguments arrive as a JSON *string*; models sometimes produce invalid JSON,
            # so a robust harness must handle that instead of crashing.
            raw_args = tc["function"].get("arguments") or "{}"
            try:
                args = json.loads(raw_args)
            except json.JSONDecodeError:
                args = {"_invalid_json": raw_args}
            tool_calls.append(ToolCall(id=tc["id"], name=tc["function"]["name"], arguments=args))

        u = data.get("usage") or {}
        return LLMResponse(
            text=msg.get("content"),
            tool_calls=tool_calls,
            usage=Usage(
                prompt_tokens=u.get("prompt_tokens", 0),
                completion_tokens=u.get("completion_tokens", 0),
            ),
            raw=data,
        )

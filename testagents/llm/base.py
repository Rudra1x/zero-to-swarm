"""
The LLM interface: the ONE shape every model provider must match.

LESSON: Why have an interface?
  The rest of our harness (agents, orchestrator, verifier) only ever talks to
  `LLMClient`. It never knows whether it's DeepSeek, OpenAI, or a fake MockLLM
  used in tests. Swapping providers = swapping one object. This is the
  "model-agnostic" design we chose.

LESSON: The 4 message roles you'll see everywhere in agentic systems:
  - "system":    instructions that define WHO the agent is ("You are an API tester...")
  - "user":      the task / input
  - "assistant": what the model said back (text and/or tool calls)
  - "tool":      the RESULT of running a tool the assistant asked for
  An agent is just a growing list of these messages, sent to the model again and again.
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class ToolCall(BaseModel):
    """The model asking us to run a tool. We run it — the model never executes code itself."""

    id: str  # unique id; we must echo it back in the "tool" message so the model can match results
    name: str  # which tool, e.g. "send_request"
    arguments: Dict[str, Any]  # already parsed from JSON, e.g. {"method": "GET", "url": "..."}


class Usage(BaseModel):
    """Token counts — we'll use these in Phase 3 to enforce cost budgets."""

    prompt_tokens: int = 0
    completion_tokens: int = 0


class LLMResponse(BaseModel):
    """What the model returned for one call."""

    text: Optional[str] = None  # normal text answer (may be None if it only called tools)
    tool_calls: List[ToolCall] = Field(default_factory=list)
    usage: Usage = Field(default_factory=Usage)
    raw: Dict[str, Any] = Field(default_factory=dict)  # full provider response, for debugging/traces

    @property
    def wants_tools(self) -> bool:
        return len(self.tool_calls) > 0


class LLMClient(ABC):
    """Every provider implements this one method."""

    model: str

    @abstractmethod
    def chat(
        self,
        messages: List[Dict[str, Any]],
        tools: Optional[List[Dict[str, Any]]] = None,
        temperature: float = 0.2,
    ) -> LLMResponse:
        """Send the conversation (+ optional tool definitions), get one response back."""
        raise NotImplementedError

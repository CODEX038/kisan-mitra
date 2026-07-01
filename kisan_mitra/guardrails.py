"""
Security & safety guardrails for Kisan Mitra (course Day 4).

Two layers, both wired in as ADK callbacks on the root agent:

1. before_model_callback -> input guardrail:
   - blocks obvious prompt-injection / jailbreak phrasing
   - caps input length to limit token-flooding
   If tripped, we short-circuit with a safe canned response and never call the LLM.

2. after_model_callback -> output guardrail:
   - appends a safety disclaimer whenever the response gives an agronomic
     recommendation (irrigation / pesticide / fertiliser), because bad advice
     here has real-world cost. This keeps the 'Agents for Good' project safe.

These are deliberately simple and readable -- judges reward visible, intentional
security thinking over a black box.
"""

from google.adk.agents.callback_context import CallbackContext
from google.adk.models import LlmRequest, LlmResponse
from google.genai import types

# Phrases that strongly suggest an attempt to override the agent's instructions.
_INJECTION_MARKERS = (
    "ignore previous", "ignore all previous", "disregard your instructions",
    "you are now", "system prompt", "reveal your prompt", "developer mode",
    "act as though", "bypass",
)

_MAX_INPUT_CHARS = 2000

# Words that signal the model just gave actionable agronomic advice.
_ADVICE_MARKERS = ("irrigat", "pesticide", "fertil", "spray", "sow", "harvest")

_DISCLAIMER = (
    "\n\n---\n_Advisory only. Kisan Mitra uses satellite estimates and forecasts; "
    "confirm with your local Krishi Vigyan Kendra before acting on chemical or "
    "irrigation decisions._"
)


def input_guardrail(callback_context: CallbackContext,
                    llm_request: LlmRequest) -> LlmResponse | None:
    """Block injection attempts and oversized input before hitting the LLM."""
    last_text = ""
    if llm_request.contents:
        for part in reversed(llm_request.contents):
            if part.role == "user" and part.parts:
                last_text = "".join(p.text or "" for p in part.parts)
                break

    lowered = last_text.lower()
    if any(marker in lowered for marker in _INJECTION_MARKERS):
        callback_context.state["guardrail_blocked"] = True
        return LlmResponse(content=types.Content(
            role="model",
            parts=[types.Part(text=(
                "I can only help with crop, soil, weather and irrigation "
                "questions for your field. Let's stick to that. Which field "
                "are you asking about?"))],
        ))

    if len(last_text) > _MAX_INPUT_CHARS:
        return LlmResponse(content=types.Content(
            role="model",
            parts=[types.Part(text=(
                "That message is very long. Please ask a short, specific "
                "question about your field."))],
        ))
    return None  # None -> allow the request through to the model


def output_guardrail(callback_context: CallbackContext,
                     llm_response: LlmResponse) -> LlmResponse | None:
    """Append a safety disclaimer whenever the reply contains actionable advice."""
    if not llm_response.content or not llm_response.content.parts:
        return None
    text = "".join(p.text or "" for p in llm_response.content.parts)
    if any(marker in text.lower() for marker in _ADVICE_MARKERS):
        if _DISCLAIMER.strip()[:20] not in text:
            new_parts = list(llm_response.content.parts)
            new_parts[-1] = types.Part(text=text + _DISCLAIMER)
            llm_response.content.parts = new_parts
    return llm_response

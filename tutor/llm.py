"""A thin wrapper around any OpenAI-compatible chat API.

Every LLM call in this project goes through `chat()`. Keeping it in one place means
that later we can log cost/latency, cache answers or swap providers in one line.
"""
from __future__ import annotations

import time

from tutor import config

_client = None
LOG = []


def summary():
    count = len(LOG)
    elapsed = sum(row["seconds"] for row in LOG)
    tokens = sum(row["prompt_tokens"] + row["completion_tokens"] for row in LOG)
    print(f"{count} calls, average {elapsed / max(1, count):.3f}s, {tokens} tokens")


def get_client():
    """Create the API client once and reuse it."""
    global _client
    if _client is None:
        from openai import OpenAI

        if not config.LLM_API_KEY and "localhost" not in config.LLM_BASE_URL:
            raise RuntimeError(
                "LLM_API_KEY is not set. Copy .env.example to .env and fill it in "
                "(see setup/setup_guide.md)."
            )
        _client = OpenAI(base_url=config.LLM_BASE_URL, api_key=config.LLM_API_KEY or "ollama", max_retries=0)
    return _client


def chat(messages: list[dict], model: str | None = None, temperature: float = 0.0,
         max_tokens: int = 800, retries: int = 3) -> str:
    """Send a list of chat messages and return the assistant's reply as a string.

    messages: e.g. [{"role": "system", "content": "..."}, {"role": "user", "content": "..."}]
    """
    model = model or config.LLM_MODEL
    if not model:
        raise RuntimeError("LLM_MODEL is not set in your .env")
    from openai import RateLimitError, APIConnectionError, InternalServerError

    client = get_client()
    start = time.perf_counter()
    for attempt in range(max(0, retries) + 1):
        try:
            response = client.chat.completions.create(
                model=model, messages=messages, temperature=temperature, max_tokens=max_tokens
            )
            break
        except (RateLimitError, APIConnectionError, InternalServerError):
            if attempt >= retries:
                raise
            time.sleep(min(2 ** attempt, 30))
    usage = getattr(response, "usage", None)
    LOG.append({"model": model, "seconds": time.perf_counter() - start,
                "prompt_tokens": getattr(usage, "prompt_tokens", 0) or 0,
                "completion_tokens": getattr(usage, "completion_tokens", 0) or 0})
    return response.choices[0].message.content or ""


def ask(question: str, system: str = "You are a helpful tutor for data structures and algorithms.") -> str:
    """Convenience: one question in, one answer out."""
    return chat([{"role": "system", "content": system}, {"role": "user", "content": question}])

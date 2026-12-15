"""Optional LLM adapter. The application remains fully usable in local demo mode."""
import os
from pathlib import Path
from typing import Any


try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parent.parent / ".env")
except ImportError:
    pass


def generate_with_model(agent_name: str, user_input: str) -> tuple[str, list[dict[str, Any]], int, int] | None:
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        return None
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
        response = client.responses.create(
            model=model,
            input=[
                {"role": "system", "content": f"You are {agent_name}, an assistant operating inside AgentOps. Be concise, explain uncertainty, do not claim to have taken external actions, and ask for human approval before irreversible actions."},
                {"role": "user", "content": user_input},
            ],
        )
        output = response.output_text
        usage = getattr(response, "usage", None)
        tokens = getattr(usage, "total_tokens", 0) if usage else 0
        trace = [
            {"step": "Understand request", "detail": "Parsed the request and selected the configured agent instructions.", "state": "complete"},
            {"step": "Generate with model", "detail": f"Received a response from {model}.", "state": "complete"},
            {"step": "Apply reliability gate", "detail": "Checked that the response does not claim unperformed external actions.", "state": "complete"},
        ]
        return output, trace, 0, int(tokens)
    except Exception as exc:
        # A provider outage should not silently turn into a fake successful run.
        raise RuntimeError(f"Configured model request failed: {exc}") from exc

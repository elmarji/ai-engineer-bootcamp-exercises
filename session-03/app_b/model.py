"""Everything that talks to the language model."""

import logging
import os

from dotenv import load_dotenv
from openai import APIError, OpenAI

logger = logging.getLogger(__name__)


def create_client():
    """Connect to the provider using the address and key saved in .env."""
    load_dotenv()
    missing = [k for k in ("LLM_BASE_URL", "LLM_API_KEY") if not os.environ.get(k)]
    if missing:
        raise RuntimeError(f"Missing {', '.join(missing)} - add them to your .env file.")
    return OpenAI(
        base_url=os.environ["LLM_BASE_URL"],
        api_key=os.environ["LLM_API_KEY"],
    )


def build_system_prompt(settings):
    """Turn the persona settings into the system prompt."""
    assistant = settings["assistant"]
    persona = assistant["persona"]

    prompt = f"You are {assistant['name']}, {persona['role']}. "
    prompt += f"Your tone is {persona['tone']}.\n"
    prompt += "Always follow these rules:\n"
    for rule in persona["rules"]:
        prompt += f"- {rule}\n"
    return prompt


def build_messages(settings, history):
    """Put the system prompt in front of the most recent turns."""
    # Keep the current user message plus the previous (max_turns - 1) full turns.
    keep = settings["history"]["max_turns"] * 2 - 1
    system_message = {"role": "system", "content": build_system_prompt(settings)}
    return [system_message] + history[-keep:]


def ask_model(client, settings, history):
    """Send the conversation to the model.

    Returns {"reply", "truncated", "messages_sent", "tokens_in", "tokens_out"}
    on success, or {"error": "..."} if the API request failed.
    """
    model = settings["model"]
    messages = build_messages(settings, history)

    try:
        response = client.chat.completions.create(
            model=model["name"],
            messages=messages,
            max_tokens=model["max_tokens"],
            temperature=model["temperature"],
        )
    except APIError as e:  # connection, auth, rate-limit and server errors
        logger.exception("Model request failed")
        return {"error": f"{type(e).__name__}: {e}"}

    choice = response.choices[0]
    usage = response.usage
    return {
        "reply": choice.message.content or "(the model returned an empty reply)",
        "truncated": choice.finish_reason == "length",
        "messages_sent": len(messages),
        "tokens_in": usage.prompt_tokens if usage else "?",
        "tokens_out": usage.completion_tokens if usage else "?",
    }

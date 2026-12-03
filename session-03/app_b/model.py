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
    # At least 1 turn, so the current message is always sent: with 0 or less,
    # history[-keep:] would slice from the wrong end and send almost everything.
    max_turns = max(1, int(settings["history"]["max_turns"]))
    keep = max_turns * 2 - 1
    system_message = {"role": "system", "content": build_system_prompt(settings)}
    return [system_message] + history[-keep:]


def ask_model(client, settings, history):
    """Send the conversation to the model.

    Returns {"reply", "truncated", "messages_sent", "tokens_in", "tokens_out"}
    on success, or {"error": "..."} if the settings are broken, the API request
    failed, or the model sent back no reply.
    """
    # Read every setting before calling the API, so a missing or misspelled
    # key in settings.json becomes a clear message instead of a crash.
    try:
        model = settings["model"]
        messages = build_messages(settings, history)
        request = {
            "model": model["name"],
            "messages": messages,
            "max_tokens": model["max_tokens"],
            "temperature": model["temperature"],
        }
    except KeyError as e:
        logger.exception("Bad settings.json")
        return {"error": f"settings.json is missing the setting {e} - check its spelling"}
    except (TypeError, ValueError) as e:
        logger.exception("Bad settings.json")
        return {"error": f"settings.json has a value of the wrong type: {e}"}

    try:
        response = client.chat.completions.create(**request)
    except APIError as e:  # connection, auth, rate-limit and server errors
        logger.exception("Model request failed")
        return {"error": f"{type(e).__name__}: {e}"}

    if not response.choices:
        logger.error("Model response had no choices: %s", response)
        return {"error": "the model sent back no reply"}

    choice = response.choices[0]
    if not choice.message.content:
        # Report it as an error rather than inventing a reply, so the
        # placeholder never ends up in the history as if the model said it.
        logger.error("Model returned an empty reply (finish_reason=%s)", choice.finish_reason)
        return {"error": "the model returned an empty reply"}

    usage = response.usage
    return {
        "reply": choice.message.content,
        "truncated": choice.finish_reason == "length",
        "messages_sent": len(messages),
        "tokens_in": usage.prompt_tokens if usage else "?",
        "tokens_out": usage.completion_tokens if usage else "?",
    }

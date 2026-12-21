from anthropic import Anthropic

client = Anthropic()

SYSTEM_PROMPT = """You are a helpful assistant. Summarize the support ticket.
Be good. Make it nice. Do whatever seems best."""


def summarize_ticket(ticket: dict) -> str:
    response = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=500,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": ticket.get("body")}],
    )
    return response.content[0].text

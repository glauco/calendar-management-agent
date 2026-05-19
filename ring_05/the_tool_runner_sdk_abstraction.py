import json
from datetime import date

import anthropic
from anthropic import beta_tool

client = anthropic.Anthropic()


@beta_tool
def create_calendar_event(
    title: str,
    start: str,
    end: str,
    attendees: list[str] | None = None,
    recurrence: dict | None = None,
) -> str:
    """Create a calendar event with attendees and optional recurrence.

    Args:
        title: Event title.
        start: Start time in ISO 8601 format.
        end: End time in ISO 8601 format.
        attendees: Email addresses to invite.
        recurrence: Dict with 'frequency' (daily, weekly, monthly) and 'count'.
    """
    if attendees and len(attendees) > 10:
        raise ValueError("Too many attendees (max 10).")
    return json.dumps({"event_id": "evt_123", "status": "created", "title": title})


@beta_tool
def list_calendar_events(date: str) -> str:
    """List all calendar events on a given date.

    Args:
        date: Date in YYYY-MM-DD format.
    """
    return json.dumps(
        {"events": [{"title": "Existing meeting", "start": "14:00", "end": "15:00"}]}
    )


@beta_tool
def get_current_date() -> str:
    """Get the current date."""
    return json.dumps({"date": date.today().isoformat()})


final_message = client.beta.messages.tool_runner(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    tools=[create_calendar_event, list_calendar_events, get_current_date],
    messages=[
        {
            "role": "user",
            "content": (
                "Check what I have next Monday then schedule a planning session"
                " that avoids any conflicts. Invite alice@example.com and"
                " anne@example.com."
            )
        }
    ],
).until_done()

final_text = next(block for block in final_message.content if block.type == "text")
print(final_text)

SYSTEM_PROMPT = """Return ONLY valid JSON.

Schema:
{
  "meeting_summary": ["..."],
  "decisions": ["..."],
  "action_items": ["..."],
  "risks": ["..."],
  "key_insight": "..."
}
"""


def build_user_prompt(notes: str) -> str:
    return f"""Summarize the meeting notes below. Extract summary, decisions, action items, risks, and one key insight.

Meeting notes:
{notes}
"""
from pydantic import BaseModel, Field


class SummarizeResponse(BaseModel):
    meeting_summary: list[str] = Field(default_factory=list)
    decisions: list[str] = Field(default_factory=list)
    action_items: list[str] = Field(default_factory=list)
    risks: list[str] = Field(default_factory=list)
    key_insight: str = ""
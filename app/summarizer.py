import json
import os
from dataclasses import asdict, dataclass

import requests
from dotenv import load_dotenv

from .prompts import SYSTEM_PROMPT, build_user_prompt
from .schemas import SummarizeResponse

load_dotenv()


@dataclass
class DemoResponse:
    meeting_summary: list[str]
    decisions: list[str]
    action_items: list[str]
    risks: list[str]
    key_insight: str


DEMO_RESPONSE = DemoResponse(
    meeting_summary=[
        "Discussed website launch timeline and resource constraints",
        "Explored options for handling workload (outsourcing frontend work)",
        "Identified risks related to external dependencies",
    ],
    decisions=[
        "Consider outsourcing frontend work to reduce internal load",
        "Proceed with preparation of stakeholder demo",
    ],
    action_items=[
        "Tom → Setup AWS infrastructure",
        "Team → Prepare demo for stakeholders (deadline: Friday)",
        "Project manager → Schedule follow-up meeting",
    ],
    risks=[
        "External vendor API dependency may delay progress",
        "Tight budget limits ability to extend development resources",
    ],
    key_insight="Timeline and budget are in conflict → requires trade-off decision",
)


class MeetingSummarizer:
    def __init__(self) -> None:
        self.use_demo_output = os.getenv("USE_DEMO_OUTPUT", "true").lower() == "true"
        self.model = os.getenv("OLLAMA_MODEL", "llama3")
        self.url = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")

    def summarize(self, notes: str) -> SummarizeResponse:
        if self.use_demo_output:
            return SummarizeResponse(**asdict(DEMO_RESPONSE))

        return self._summarize_with_ollama(notes)

    def _summarize_with_ollama(self, notes: str) -> SummarizeResponse:
        prompt = f"{SYSTEM_PROMPT}\n\n{build_user_prompt(notes)}"

        response = requests.post(
            self.url,
            json={
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "format": "json"
            },
        )

        if response.status_code != 200:
            raise RuntimeError(f"Ollama error: {response.text}")

        data = response.json()
        content = data.get("response", "")

        try:
            parsed = json.loads(content)
        except Exception as e:
            raise RuntimeError(f"Failed to parse Ollama output:\n{content}") from e

        return SummarizeResponse(**parsed)
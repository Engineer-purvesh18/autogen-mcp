"""Minimal self-contained AutoGen-style example for a birthday note prompt.

This file stays dependency-free and mirrors the repository's mocked MCP/Notion
pattern by showing how an agent could turn a birthday note request into a
Notion-style page payload.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Dict


@dataclass
class MockNotionMCPClient:
    """Tiny mocked MCP client that pretends to create a Notion page."""

    def create_page(self, title: str, content: str) -> Dict[str, str]:
        return {
            "title": title,
            "content": content,
            "status": "created",
        }


class BirthdayNoteAgent:
    """A minimal agent that formats a birthday note request."""

    def __init__(self, client: MockNotionMCPClient) -> None:
        self.client = client

    def run(self, person_name: str, occasion_date: date) -> Dict[str, str]:
        title = f"Birthday Note: {person_name}"
        content = (
            f"Wish {person_name} a happy birthday on {occasion_date.isoformat()}. "
            f"Mention appreciation, a warm wish, and a friendly closing."
        )
        return self.client.create_page(title=title, content=content)


if __name__ == "__main__":
    agent = BirthdayNoteAgent(MockNotionMCPClient())
    result = agent.run(person_name="Alex", occasion_date=date(2027, 1, 2))
    print(result)

"""Minimal self-contained example of an AutoGen-style agent that creates a meeting note via a mocked Notion MCP client.

This file is intentionally dependency-free and runnable as-is.
"""

from dataclasses import dataclass
from typing import Any, Dict


@dataclass
class MockNotionMCPClient:
    """Tiny stand-in for a Notion MCP client."""

    def create_page(self, title: str, content: str) -> Dict[str, Any]:
        return {
            "tool": "notion.create_page",
            "page": {
                "title": title,
                "content": content,
            },
            "status": "mocked",
        }


class MeetingNoteAgent:
    def __init__(self, client: MockNotionMCPClient):
        self.client = client

    def handle(self, request: str) -> Dict[str, Any]:
        title = "Meeting Notes"
        content = f"Request: {request}\n\nSummary: capture decisions, action items, and blockers."
        return self.client.create_page(title=title, content=content)


if __name__ == "__main__":
    agent = MeetingNoteAgent(MockNotionMCPClient())
    result = agent.handle("Create meeting notes for today's planning session.")
    print(result)

"""A tiny, self-contained AutoGen-style MCP example.

This script demonstrates how an agent might ask a mocked Notion MCP client
for a daily note page, keeping the repository runnable without external deps.
"""

from dataclasses import dataclass
from typing import Any, Dict


@dataclass
class MockNotionMCPClient:
    """Minimal stand-in for a Notion MCP client."""

    def create_daily_note(self, title: str) -> Dict[str, Any]:
        return {
            "tool": "notion.create_page",
            "args": {
                "title": title,
                "status": "draft",
            },
            "result": {
                "page_id": "daily-note-001",
                "url": f"https://notion.example/{title.replace(' ', '-').lower()}",
            },
        }


class DailyNoteAgent:
    """Very small agent that routes one request to the mocked MCP client."""

    def __init__(self, client: MockNotionMCPClient) -> None:
        self.client = client

    def run(self, request: str) -> Dict[str, Any]:
        if "daily note" in request.lower():
            return self.client.create_daily_note("Daily Note")
        return {"error": "Unsupported request"}


if __name__ == "__main__":
    agent = DailyNoteAgent(MockNotionMCPClient())
    print(agent.run("Please create a daily note in Notion."))

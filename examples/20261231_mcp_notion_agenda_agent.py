"""Minimal self-contained MCP-style Notion agenda example.

This file mirrors the repository's pattern of tiny runnable examples that
simulate an AutoGen agent delegating work to a mocked Notion MCP client.
"""

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class MockNotionMCPClient:
    """A tiny stand-in for a Notion MCP client."""

    def create_page(self, title: str, blocks: List[str]) -> Dict[str, object]:
        return {
            "title": title,
            "blocks": blocks,
            "status": "created",
        }


class AgendaAgent:
    """Simple agent that converts a meeting topic into an agenda page."""

    def __init__(self, client: MockNotionMCPClient) -> None:
        self.client = client

    def run(self, topic: str) -> Dict[str, object]:
        agenda_items = [
            f"Welcome and goals for {topic}",
            "Review current status",
            "Decide next steps and owners",
        ]
        return self.client.create_page(
            title=f"Agenda: {topic}",
            blocks=agenda_items,
        )


if __name__ == "__main__":
    agent = AgendaAgent(MockNotionMCPClient())
    result = agent.run("Q1 planning")
    print(result)

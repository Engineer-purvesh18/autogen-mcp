"""Minimal self-contained AutoGen-style example for creating a status note via a mocked Notion MCP client.

This file stays dependency-free so the repository remains runnable without external services.
"""

from dataclasses import dataclass
from typing import Dict


@dataclass
class MockNotionMCPClient:
    """Tiny fake MCP client that records the page payload it would send."""

    def create_page(self, title: str, content: str) -> Dict[str, str]:
        return {
            "tool": "notion.create_page",
            "title": title,
            "content": content,
            "status": "mocked",
        }


class SimpleAgent:
    """A minimal AutoGen-style router for a status note request."""

    def __init__(self, mcp_client: MockNotionMCPClient) -> None:
        self.mcp_client = mcp_client

    def handle(self, request: str) -> Dict[str, str]:
        title = "Daily Status Note"
        content = f"Requested note: {request}"
        return self.mcp_client.create_page(title=title, content=content)


if __name__ == "__main__":
    agent = SimpleAgent(MockNotionMCPClient())
    result = agent.handle("Summarize today's progress and blockers.")
    print(result)

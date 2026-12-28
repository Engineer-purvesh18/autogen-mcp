"""Minimal self-contained MCP-style checklist agent example.

This example mirrors the repository's pattern: a tiny AutoGen-style agent
routes a user request to a mocked Notion MCP client and prints the result.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass
class MockNotionMCPClient:
    """Tiny in-memory stand-in for a Notion MCP client."""

    def create_page(self, title: str, content: str) -> Dict[str, str]:
        return {
            "tool": "notion.create_page",
            "title": title,
            "content": content,
        }


class ChecklistAgent:
    """Minimal agent that turns a request into a checklist page."""

    def __init__(self, mcp_client: MockNotionMCPClient) -> None:
        self.mcp_client = mcp_client

    def run(self, request: str) -> Dict[str, str]:
        title = "Checklist"
        content = f"Checklist generated from request: {request}\n- [ ] Review task\n- [ ] Complete task"
        return self.mcp_client.create_page(title=title, content=content)


def main() -> None:
    agent = ChecklistAgent(MockNotionMCPClient())
    result = agent.run("Create a simple checklist for today's priorities")
    print(result)


if __name__ == "__main__":
    main()

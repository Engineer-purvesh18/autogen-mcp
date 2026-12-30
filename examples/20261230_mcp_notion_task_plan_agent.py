"""Minimal AutoGen-style MCP example for creating a task plan in Notion.

This self-contained script mocks a tiny Notion MCP client and shows how an agent
might turn a user request into a structured page payload.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List


@dataclass
class MockNotionMCPClient:
    """A tiny stand-in for a Notion MCP client."""

    def create_page(self, title: str, blocks: List[Dict[str, Any]]) -> Dict[str, Any]:
        return {
            "ok": True,
            "tool": "notion.create_page",
            "page": {"title": title, "blocks": blocks},
        }


class TaskPlanAgent:
    def __init__(self, client: MockNotionMCPClient) -> None:
        self.client = client

    def handle(self, request: str) -> Dict[str, Any]:
        title = "Task Plan"
        blocks = [
            {"type": "heading_2", "text": "Request"},
            {"type": "paragraph", "text": request},
            {"type": "heading_2", "text": "Plan"},
            {"type": "bulleted_list_item", "text": "Break the work into small steps."},
            {"type": "bulleted_list_item", "text": "Assign owners and deadlines."},
            {"type": "bulleted_list_item", "text": "Review progress and adjust."},
        ]
        return self.client.create_page(title=title, blocks=blocks)


def main() -> None:
    client = MockNotionMCPClient()
    agent = TaskPlanAgent(client)
    result = agent.handle("Create a task plan for launching the new feature next week.")
    print(result)


if __name__ == "__main__":
    main()

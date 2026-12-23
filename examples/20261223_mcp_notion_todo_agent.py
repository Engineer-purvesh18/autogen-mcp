"""Minimal MCP-style Notion todo agent example.

This self-contained script shows how an AutoGen-like agent could route a user
request to a mocked Notion MCP client without external dependencies.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List


class MockNotionMCPClient:
    """Tiny in-memory stand-in for a Notion MCP server."""

    def __init__(self) -> None:
        self.pages: List[Dict[str, Any]] = []

    def create_todo_page(self, title: str, status: str = "Not started") -> Dict[str, Any]:
        page = {
            "id": f"page_{len(self.pages) + 1}",
            "title": title,
            "status": status,
        }
        self.pages.append(page)
        return page


@dataclass
class SimpleAgent:
    name: str
    notion_client: MockNotionMCPClient
    memory: List[str] = field(default_factory=list)

    def handle(self, message: str) -> str:
        self.memory.append(message)
        if "todo" in message.lower() or "task" in message.lower():
            title = message.strip().rstrip(".")
            page = self.notion_client.create_todo_page(title=title)
            return f"[{self.name}] Created Notion todo page: {page['id']} -> {page['title']}"
        return f"[{self.name}] I can help create Notion todos if you mention a task."


def main() -> None:
    client = MockNotionMCPClient()
    agent = SimpleAgent(name="MCPAgent", notion_client=client)

    prompt = "Create a todo to review the AutoGen MCP example"
    result = agent.handle(prompt)

    print(result)
    print(f"Stored pages: {client.pages}")


if __name__ == "__main__":
    main()

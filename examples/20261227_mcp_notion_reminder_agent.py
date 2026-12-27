#!/usr/bin/env python3
"""Minimal self-contained reminder agent example for the MCP + Notion repo.

This example mirrors the repository's pattern: a tiny AutoGen-style agent that
routes a user request to a mocked Notion MCP client without external deps.
"""

from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class MockNotionMCPClient:
    """Tiny stand-in for a Notion MCP client."""

    def create_page(self, database: str, title: str, body: str) -> Dict[str, Any]:
        return {
            "ok": True,
            "database": database,
            "title": title,
            "body": body,
            "page_url": f"https://notion.local/{database}/{title.lower().replace(' ', '-')}",
        }


class ReminderAgent:
    def __init__(self, notion_client: MockNotionMCPClient):
        self.notion_client = notion_client

    def run(self, request: str) -> Dict[str, Any]:
        title = "Reminder"
        body = f"Reminder request: {request}"
        return self.notion_client.create_page("reminders", title, body)


def main() -> None:
    agent = ReminderAgent(MockNotionMCPClient())
    result = agent.run("Remind me to review the weekly project notes at 3 PM.")
    print(result)


if __name__ == "__main__":
    main()

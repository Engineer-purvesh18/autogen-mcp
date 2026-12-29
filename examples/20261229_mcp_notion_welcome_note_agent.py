"""Self-contained example: create a welcome note via a mocked Notion MCP client.

This keeps the repository runnable without external dependencies while showing the
shape of an AutoGen-style request routed through an MCP-like tool.
"""

from dataclasses import dataclass
from typing import Any, Dict


@dataclass
class MockNotionMCPClient:
    def create_page(self, title: str, content: str) -> Dict[str, Any]:
        return {
            "tool": "notion.create_page",
            "title": title,
            "content": content,
            "status": "mocked-success",
        }


class WelcomeNoteAgent:
    def __init__(self, client: MockNotionMCPClient) -> None:
        self.client = client

    def handle(self, user_request: str) -> Dict[str, Any]:
        title = "Welcome Note"
        content = f"User request: {user_request}\n\nWelcome aboard!"
        return self.client.create_page(title=title, content=content)


if __name__ == "__main__":
    agent = WelcomeNoteAgent(MockNotionMCPClient())
    result = agent.handle("Please draft a short welcome note for new teammates.")
    print(result)

"""Minimal self-contained example of an AutoGen-style agent using a mocked MCP client.

This example focuses on a simple prompt-summary workflow: the agent accepts a user
request, asks a mocked MCP client to summarize it for a Notion page, and returns
a structured result. It stays dependency-free so the repository remains runnable.
"""

from dataclasses import dataclass
from typing import Dict


@dataclass
class MockNotionMCPClient:
    """Tiny mocked MCP client that pretends to create a Notion summary page."""

    def create_summary_page(self, prompt: str) -> Dict[str, str]:
        return {
            "tool": "notion.create_page",
            "title": "Prompt Summary",
            "content": f"Summary generated from request: {prompt}",
        }


class SummaryAgent:
    def __init__(self, client: MockNotionMCPClient):
        self.client = client

    def run(self, prompt: str) -> str:
        result = self.client.create_summary_page(prompt)
        return (
            f"Created {result['tool']} with title '{result['title']}'.\n"
            f"Content: {result['content']}"
        )


if __name__ == "__main__":
    agent = SummaryAgent(MockNotionMCPClient())
    print(agent.run("Summarize my ideas for a new project workspace in Notion."))

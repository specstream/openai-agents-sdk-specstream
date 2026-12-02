"""The same agent on SpecStream's MCP server: the Responses API calls the server itself, so there is no tool code.

    export SPECSTREAM_API_KEY=...  OPENAI_API_KEY=...
    python agent_mcp.py "What changed in the latest Kubernetes release?"

`?tools=search` lists only search_web, read_pages and the two search history tools. Drop it for every tool:
Deep Search tables, research reports, ready data lists and the browser.
"""

import os
import sys

from agents import Agent, HostedMCPTool, Runner

specstream = HostedMCPTool(
    tool_config={
        "type": "mcp",
        "server_label": "specstream",
        "server_url": "https://api.specstream.ai/mcp?tools=search",
        "headers": {"Authorization": "Bearer " + os.environ.get("SPECSTREAM_API_KEY", "")},
        "require_approval": "never",
    }
)

agent = Agent(
    name="Live web researcher (MCP)",
    instructions="Answer from the live web with the SpecStream tools, and end with the URLs you used.",
    tools=[specstream],
    **({"model": os.environ["AGENT_MODEL"]} if os.environ.get("AGENT_MODEL") else {}),
)


if __name__ == "__main__":
    if not os.environ.get("SPECSTREAM_API_KEY"):
        raise SystemExit("Set SPECSTREAM_API_KEY. Create a key under Agents & API at https://specstream.ai/workspace")
    result = Runner.run_sync(agent, " ".join(sys.argv[1:]) or "What changed in the latest Kubernetes release?")
    print(result.final_output)

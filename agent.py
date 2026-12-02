"""An OpenAI Agents SDK agent that searches the live web and reads pages with SpecStream, then cites them.

    pip install -r requirements.txt
    export SPECSTREAM_API_KEY=...  OPENAI_API_KEY=...
    python agent.py "Which US states passed AI hiring laws in 2026?"

AGENT_MODEL picks the model (any model id the Agents SDK accepts); without it the SDK uses its default.
"""

import os
import sys

from agents import Agent, Runner, function_tool

from specstream_api import extract, search


@function_tool
def web_search(query: str, num: int = 10) -> dict:
    """Search the live web. Returns up to `num` results, each with title, url, publish date and a snippet of the
    page lines that best match the question.

    Args:
        query: the question in everyday words, in any language.
        num: how many results, 1 to 10.
    """
    return search(query, num=max(1, min(num, 10)))


@function_tool
def read_pages(urls: list[str]) -> list[dict]:
    """Read the main text of 1 to 20 web pages or documents (PDF, Word, Excel) as Markdown, with title and date.

    Args:
        urls: the full addresses of the pages to read.
    """
    return extract(urls)


INSTRUCTIONS = (
    "Answer from the live web. Search first, read the two or three pages that answer best, "
    "and quote only what those pages say. End with the URLs you used."
)

agent = Agent(
    name="Live web researcher",
    instructions=INSTRUCTIONS,
    tools=[web_search, read_pages],
    **({"model": os.environ["AGENT_MODEL"]} if os.environ.get("AGENT_MODEL") else {}),
)


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "Which US states passed AI hiring laws in 2026?"
    result = Runner.run_sync(agent, question)
    print(result.final_output)

# OpenAI Agents SDK with live web search and page reading

Two `function_tool` tools that give an OpenAI Agents SDK agent the live web through [SpecStream](https://specstream.ai/integrations/openai?src=gh-openai-agents), the live web data engine: search at $1 per 1,000 calls on the fast tier (937 ms median over 6,548 live calls in the 7 days to December 1, 2026), and page reading at $0.80 per 1,000 pages. A page with no text is not charged.

| File | What it is |
|---|---|
| `agent.py` | `web_search` and `read_pages` as `@function_tool` tools, an `Agent` that cites its pages, `Runner.run_sync` |
| `agent_mcp.py` | The same agent on SpecStream's MCP server through `HostedMCPTool`, with no tool code |
| `specstream_api.py` | The two calls both tools wrap, `search()` and `extract()`, standard library only |

## Run it

Get a key under Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace). A new account gets $2 of credit with no card: 2,000 fast searches or 2,500 pages read.

```bash
git clone https://github.com/specstream/openai-agents-sdk-specstream
cd openai-agents-sdk-specstream
python specstream_api.py check          # live, no key, no cost: the API answers and lists ready data

pip install -r requirements.txt
export SPECSTREAM_API_KEY=your_key OPENAI_API_KEY=your_openai_key
python agent.py "Which US states passed AI hiring laws in 2026?"
AGENT_MODEL=<a model id> python agent_mcp.py "What changed in the latest Kubernetes release?"
```

## The tools

```python
from agents import Agent, Runner, function_tool
from specstream_api import extract, search

@function_tool
def web_search(query: str, num: int = 10) -> dict:
    """Search the live web."""
    return search(query, num=num)

@function_tool
def read_pages(urls: list[str]) -> list[dict]:
    """Read the main text of 1 to 20 pages as Markdown."""
    return extract(urls)

agent = Agent(name="Live web researcher", instructions="Cite the URLs you used.", tools=[web_search, read_pages])
print(Runner.run_sync(agent, "Who won the 2026 Turing Award?").final_output)
```

`web_search` returns each result's `title`, `url`, `published` date and a `snippet` of the page lines that best match the question. `read_pages` returns each page's main text as Markdown, without menus, footers or ads, with `title`, `published` and a `status`: `ok`, `blocked`, `not_found`, `empty`, `unsupported` or `invalid_url`. PDFs, Word and Excel files come back as text. When a live page is slow or refuses, the text comes from SpecStream's own dated copy, marked `read_from: archive`.

## On the MCP server instead

`https://api.specstream.ai/mcp` is a Streamable HTTP MCP server. `agent_mcp.py` hands it to the Responses API with `HostedMCPTool`; `?tools=search` keeps the list to `search_web`, `read_pages` and the two search history tools. Without it the agent also gets Deep Search (every match on the live web as rows, a source URL on each value), cited research reports and the ready data lists. Setup for other clients: [specstream.ai/docs/mcp](https://specstream.ai/docs/mcp).

## Prices

| | Price |
|---|---|
| Fast web search | $1 per 1,000 searches |
| Web search, full engine | $5 per 1,000 searches |
| Extract API | $0.80 per 1,000 pages |
| Deep Search | 5¢, 15¢ or $1 a row; duplicates and rows a page contradicts are free |
| Free credit when you sign up | $2, which is 2,000 fast searches, no card |
| [Monthly Pro Pass](https://specstream.ai/v1/billing/credit-plans/checkout?plan=starter) | $49 a month: 5,000 ready list rows a month across every list and $49 of API credit |

## More

* SpecStream for agent builders: [specstream.ai/for/agent-builders](https://specstream.ai/for/agent-builders)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)
* The same tools for CrewAI, AutoGen and PydanticAI: [crewai-autogen-pydanticai-specstream](https://github.com/specstream/crewai-autogen-pydanticai-specstream)

## Compare and switch

* Side by side: [SerpApi alternative](https://specstream.ai/alternatives/serpapi), [Exa alternative](https://specstream.ai/alternatives/exa), [Tavily alternative](https://specstream.ai/alternatives/tavily), [Firecrawl alternative](https://specstream.ai/alternatives/firecrawl)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* EU compliance data on the same key: [DORA Register of Information template](https://specstream.ai/dora-register-of-information-template), [NIS2 vendor monitoring](https://specstream.ai/nis2-vendor-monitoring), [EU AI Act vendor inventory](https://specstream.ai/eu-ai-act-vendor-inventory) and [due diligence answers](https://specstream.ai/compliance-ddq)
* Ready datasets searched in plain words: [dataset finder](https://specstream.ai/tools/dataset-finder), and open samples with DOIs: [SpecStream tools](https://zenodo.org/records/23904369) and [Open Web Authority 100K](https://zenodo.org/records/24798026)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT

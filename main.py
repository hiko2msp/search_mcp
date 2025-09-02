"""
FastMCP quickstart example.

cd to the `examples/snippets/clients` directory and run:
    uv run server fastmcp_quickstart stdio
"""

from mcp.server.fastmcp import FastMCP
from lib.search_tools import get_content, batch_search, SearchResult
from lib.llm import chat_completion
import asyncio
from typing import List, Optional

mcp = FastMCP("GoogleSearchMCP")

@mcp.tool(name="get_url_content", description="Used when a URL is provided. Returns the page content in markdown.", )
async def get_url_content(url: str) -> Optional[str]:
    return await get_content(url)

@mcp.tool(name="search_articles", description="Takes a Google search query and returns a list of articles.", )
async def search_articles(keyword: str) -> list[SearchResult]:
    return await batch_search(keyword, num_results=3)

@mcp.tool(
    name="summarize_search_results",
    description="Retrieves the contents of articles found via Google search, summarizes them, and returns an answer related to the keyword.",
)
async def summarize_search_results(keyword: str) -> str:
    # 1. Get search results
    search_results: List[SearchResult] = await batch_search(keyword, num_results=5)

    # 2. Fetch content from each article URL in parallel
    async def fetch_content(result: SearchResult) -> str:
        return await get_content(result.link)

    contents = await asyncio.gather(*(fetch_content(r) for r in search_results))

    # 3. Combine article contents and generate a summary
    combined_content = "\n\n".join(contents)
    prompt = (
        f"The following are contents from multiple articles related to the keyword \"{keyword}\".\n"
        "Please summarize them and provide a concise answer to the question.\n\n"
        f"{combined_content}"
    )
    summary = await chat_completion(prompt)

    return summary

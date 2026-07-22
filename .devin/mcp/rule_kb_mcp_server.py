#!/usr/bin/env python3
"""
MCP server exposing the local rule_kb index as a tool.

Usage:
    python .devin/mcp/rule_kb_mcp_server.py

Transport: stdio (compatible with Claude Desktop, Cursor, and other MCP clients).
"""

import sys
from pathlib import Path

# rule_kb.py lives in the project root (C:\Users\sunil by default).
ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))

from mcp.server.fastmcp import FastMCP

import rule_kb

try:
    INDEX = rule_kb.load_index(rule_kb.DEFAULT_INDEX)
except FileNotFoundError as exc:
    raise SystemExit(
        f"Index not found: {rule_kb.DEFAULT_INDEX}\n"
        "Run 'python C:\\Users\\sunil\\rule_kb.py --build' first."
    ) from exc

mcp = FastMCP("rule-kb")


def _format_results(results: list[tuple[int, float]], index: dict) -> list[dict]:
    """Convert internal search results into a stable JSON-friendly list."""
    formatted = []
    for doc_id, score in results:
        chunk = index["chunks"][doc_id]
        formatted.append(
            {
                "score": round(score, 6),
                "source": str(chunk["source"]),
                "header": chunk["header"],
                "content": chunk["content"],
            }
        )
    return formatted


@mcp.tool()
async def query_kb(query: str, top_k: int = 5) -> dict:
    """
    Search the local rule / spec knowledge base.

    Args:
        query: Natural language or keyword query.
        top_k: Number of top results to return (default 5, max 20).

    Returns:
        A dict with the original query and a list of ranked results.
    """
    top_k = max(1, min(top_k, 20))
    results = rule_kb.search(query, INDEX, top_k=top_k)
    return {
        "query": query,
        "result_count": len(results),
        "results": _format_results(results, INDEX),
    }


@mcp.tool()
async def rebuild_kb() -> dict:
    """
    Rebuild the rule_kb index from the configured source directories.

    Returns:
        A status dict with the number of indexed chunks.
    """
    chunks = rule_kb.build_chunks(rule_kb.DEFAULT_RULE_DIRS)
    if not chunks:
        return {"status": "error", "message": "No Markdown or PDF files found."}
    new_index = rule_kb.build_index(chunks)
    rule_kb.save_index(new_index, rule_kb.DEFAULT_INDEX)
    global INDEX
    INDEX = new_index
    return {"status": "ok", "chunks": len(chunks)}


if __name__ == "__main__":
    mcp.run(transport="stdio")

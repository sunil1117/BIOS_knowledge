# Rule KB MCP Server

A stdio-based MCP (Model Context Protocol) server that exposes the local `rule_kb` index to any MCP-compatible client such as Claude Desktop or Cursor.

## Tools exposed

| Tool | Description |
|------|-------------|
| `query_kb` | Search the rule/spec knowledge base. |
| `rebuild_kb` | Rebuild the index from the configured source directories. |

## Requirements

- Python 3.10+
- `mcp` Python SDK (`pip install mcp`)
- Existing `C:\Users\sunil\rule_kb.json` index (run `python C:\Users\sunil\rule_kb.py --build` first)

## Manual test

```powershell
python C:\Users\sunil\.devin\mcp\test_mcp.py
```

## Cursor setup (already configured)

A project-level config has been created at:

```text
C:\Users\sunil\.cursor\mcp.json
```

If you want this globally for Cursor instead, copy the same block to:

```text
%USERPROFILE%\.cursor\mcp.json
```

Restart Cursor. The `rule-kb` tools should appear in the MCP panel.

## Claude Desktop setup

Edit `%APPDATA%\Claude\claude_desktop_config.json` and add the `rule-kb` server:

```json
{
  "mcpServers": {
    "rule-kb": {
      "type": "stdio",
      "command": "python",
      "args": [
        "C:\\Users\\sunil\\.devin\\mcp\\rule_kb_mcp_server.py"
      ]
    }
  }
}
```

Restart Claude Desktop. The `rule-kb` tools will appear as available tools.

## Windsurf / other clients

The server uses stdio transport. Add any MCP server config pointing to:

```text
python C:\Users\sunil\.devin\mcp\rule_kb_mcp_server.py
```

The server writes no files or logs to stdout except valid MCP messages.

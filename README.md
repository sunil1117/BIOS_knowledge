# BIOS Knowledge Base (rule_kb)

A lightweight, local question-answering tool over BIOS/UEFI/firmware rules, specifications, and web documents.

## Features

- Index local Markdown files and PDFs with TF-IDF.
- CLI, JSON, and interactive query modes.
- MCP server for Claude Desktop / Cursor integration.
- PDF extraction caching for fast rebuilds.

## Quick start

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Place your source documents under the configured directories in `rule_kb.py` (or edit `DEFAULT_RULE_DIRS`) and build the index:

   ```bash
   python rule_kb.py --build
   ```

3. Query the index:

   ```bash
   python rule_kb.py --query "Modern Standby firmware notifications"
   python rule_kb.py --query "I2C START STOP" --json
   python rule_kb.py --interactive
   ```

## MCP server

The MCP server exposes two tools: `query_kb` and `rebuild_kb`.

Run manually:

```bash
python .devin/mcp/rule_kb_mcp_server.py
```

See `.devin/mcp/README.md` for Claude Desktop / Cursor setup.

## Repository contents

| Path | Description |
|------|-------------|
| `rule_kb.py` | Main indexing and query engine |
| `rule_kb_webdocs/` | Downloaded Microsoft Learn reference pages |
| `.devin/mcp/` | MCP server and config samples |
| `parse_bugchecks.py` | Helper script for parsing Microsoft bug check index |

## Notes

- `rule_kb.json` (the generated index) and `rule_kb.pdf_cache.json` are intentionally excluded from git because they are large and specific to your local PDF collection.
- PDF specification files under `D:\Spec\` are not included in this repository; configure `DEFAULT_RULE_DIRS` to point to your own copy.

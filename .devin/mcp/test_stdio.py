import json
import subprocess

init = {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "test", "version": "1.0.0"}}}
list_tools = {"jsonrpc": "2.0", "id": 2, "method": "tools/list"}
call_tool = {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "query_kb", "arguments": {"query": "I2C START STOP", "top_k": 2}}}

messages = "\n".join(json.dumps(m) for m in [init, list_tools, call_tool]) + "\n"
proc = subprocess.run(
    ["python", r"C:\Users\sunil\.devin\mcp\rule_kb_mcp_server.py"],
    input=messages,
    text=True,
    capture_output=True,
)
print("STDOUT:")
print(proc.stdout)
print("STDERR:")
print(proc.stderr)

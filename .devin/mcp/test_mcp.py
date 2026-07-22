import asyncio
import sys

sys.path.insert(0, r"C:\Users\sunil\.devin\mcp")
import rule_kb_mcp_server as srv

async def main():
    out = await srv.query_kb("I2C START STOP", top_k=3)
    print("result_count:", out["result_count"])
    for r in out["results"][:2]:
        print(f"  [{r['score']:.3f}] {r['source']}")

asyncio.run(main())

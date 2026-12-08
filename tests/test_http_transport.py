"""MultiMCP can talk to an MCP server over streamable HTTP (what Graftcode's gateway exposes at /mcp)."""
import asyncio, json, socket, subprocess, sys, time
from pathlib import Path
from backend.mcp_client import MultiMCP

SERVER = str(Path(__file__).with_name("http_mcp_server.py"))


def test_http_server_tools_listed_and_callable(tmp_path):
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]
    p = subprocess.Popen([sys.executable, SERVER, str(port)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try:
                socket.create_connection(("127.0.0.1", port), timeout=0.2).close(); break
            except OSError:
                time.sleep(0.2)
        cfg = tmp_path / "s.json"; cfg.write_text(json.dumps({"t": {"url": f"http://127.0.0.1:{port}/mcp"}}))

        async def go():
            async with MultiMCP(cfg) as m:
                assert m.tools["t__add"]["is_write"] is False and m.tools["t__createThing"]["is_write"] is True
                assert set(m.tools["t__add"]["inputSchema"]["properties"]) == {"a", "b"}
                return await m.call("t__add", {"a": 2, "b": 3})
        assert asyncio.run(go()) == "5"
    finally:
        p.terminate()

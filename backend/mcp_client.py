"""Connects to several MCP servers (stdio command, or HTTP/SSE url); namespaces tools as <server>__<tool>; classifies read/write."""
import json, os, re
from contextlib import AsyncExitStack
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.sse import sse_client
from mcp.client.stdio import stdio_client
from mcp.client.streamable_http import streamablehttp_client
from dotenv import load_dotenv

WRITE_WORDS = re.compile(r"post|put|patch|delete|create|update|escalate|remove|send|submit|approve|cancel", re.I)
ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")


def expand(env):
    """Replace ${VAR} in server env values from the process environment, so secrets stay out of committed config."""
    return {k: re.sub(r"\$\{(\w+)\}", lambda m: os.environ.get(m.group(1), ""), v) for k, v in env.items()} if env else None


def classify(tool) -> tuple[bool, str]:
    """Returns (is_write, source). Trusts MCP annotations when present, else falls back to name/description words."""
    ann = getattr(tool, "annotations", None)
    if ann is not None and ann.readOnlyHint is not None:
        return (not ann.readOnlyHint), "annotation"
    return bool(WRITE_WORDS.search(tool.name) or WRITE_WORDS.search(tool.description or "")), "heuristic"


class MultiMCP:
    def __init__(self, config_path=os.environ.get("FLOWPROOF_SERVERS") or ROOT / "servers.json"):
        self.config = json.loads(Path(config_path).read_text())
        self.sessions, self.tools, self._stack = {}, {}, AsyncExitStack()

    async def _open(self, c):
        """A server entry is either {"command": ...} (stdio) or {"url": ..., "transport": "http"|"sse", "headers": {...}}."""
        if "url" in c:
            headers = expand(c.get("headers"))
            if c.get("transport") == "sse":
                return await self._stack.enter_async_context(sse_client(c["url"], headers=headers))
            r, w, _ = await self._stack.enter_async_context(streamablehttp_client(c["url"], headers=headers))
            return r, w
        params = StdioServerParameters(command=c["command"], args=c.get("args", []), env=expand(c.get("env")), cwd=str(ROOT))
        return await self._stack.enter_async_context(stdio_client(params))

    async def __aenter__(self):
        for name, c in self.config.items():
            r, w = await self._open(c)
            s = await self._stack.enter_async_context(ClientSession(r, w))
            await s.initialize()
            self.sessions[name] = s
            for t in (await s.list_tools()).tools:
                # shortcut: relies on a private SDK cache. FlowProof reads text content only, and some servers (Graftcode) advertise an
                # output schema but return no structured content, which makes the SDK raise after the call already ran. Upgrade: a public hook.
                s._tool_output_schemas[t.name] = None
                is_write, src = classify(t)
                self.tools[f"{name}__{t.name}"] = {"server": name, "name": t.name, "description": t.description or "",
                                                    "inputSchema": t.inputSchema, "is_write": is_write, "write_source": src}
        return self

    async def __aexit__(self, *a):
        await self._stack.aclose()

    async def call(self, full_name: str, args: dict) -> str:
        t = self.tools[full_name]
        res = await self.sessions[t["server"]].call_tool(t["name"], args)
        return "".join(c.text for c in res.content if getattr(c, "text", None))

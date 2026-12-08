# FlowProof on Graftcode

A small IT-operations service (tickets and assets) exposed to AI agents through the [Graftcode](https://graftcode.com) Gateway's MCP support,
used to test whether an agent can complete real workflows with Graftcode-generated tools. It serves the same seed data as the Synapse demo,
so the same ground-truth checks apply.

## Run it (needs Docker)
```bash
sh graftcode/run.sh        # builds the image (installs the Graftcode Gateway, gg) and starts it on http://localhost:8090
```
MCP endpoint: `http://localhost:8090/mcp` · Graftcode Vision portal: `http://localhost:8090/GV`

## Point FlowProof at it
```bash
export FLOWPROOF_SERVERS=servers.graftcode.json FLOWPROOF_SCENARIOS=graftcode.yaml
uv run python cli/flowproof.py tools      # what Graftcode generated: names, read/write, schemas
uv run python cli/flowproof.py lint       # descriptions that promise parameters the schema hides
uv run python cli/flowproof.py run --runs 3
```

## Live update
`sh graftcode/demo/add_method.sh` adds `warrantyHistory` and restarts the gateway; `sh graftcode/demo/remove_method.sh` resets it.

## Findings so far (Graftcode Gateway 1.5.2, Node.js module, run in Docker on ARM64)
1. Export shape matters. `module.exports = ItOps;` failed every call with `Type ItOps not found` (while listing ItOps as available).
   `module.exports = { ItOps };`, as in Graftcode's own MCP quick start, works.
2. Arrays and objects come back as `<unsupported value>`. The generated output schema only allows string, integer or number, so methods return JSON text.
3. The gateway advertises an output schema but returns no structured content, so the MCP SDK client raises an error after the call has already run.
4. JavaScript has no optional parameters here: every parameter is `required`, typed `string | integer | number`, so agents fill filters they should omit.
5. Only the first sentence of a method's comment becomes the tool description ("This changes data" was dropped), and tools carry no read-only annotations.
6. Parameter names and per-parameter descriptions from JSDoc do reach the schema, unlike Synapse hosted mode, which drops query parameters.

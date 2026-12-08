# FlowProof on Graftcode

A small IT-operations service (tickets and assets) exposed to AI agents through the [Graftcode](https://graftcode.com) Gateway's MCP support,
used to test whether an agent can complete real workflows with Graftcode-generated tools. It serves the same seed data as the Synapse demo,
so the same ground-truth checks apply.

## Run it (needs Docker)
```bash
sh graftcode/run.sh        # builds the image (installs the Graftcode Gateway, gg) and starts it on http://localhost:8080
```
MCP endpoint: `http://localhost:8080/mcp` · Graftcode Vision portal: `http://localhost:8080/GV`

## Point FlowProof at it
```bash
export FLOWPROOF_SERVERS=servers.graftcode.json FLOWPROOF_SCENARIOS=graftcode.yaml
uv run python cli/flowproof.py tools      # what Graftcode generated: names, read/write, schemas
uv run python cli/flowproof.py lint       # descriptions that promise parameters the schema hides
uv run python cli/flowproof.py run --runs 3
```

## Live update
`sh graftcode/demo/add_method.sh` adds `warrantyHistory` and restarts the gateway; `sh graftcode/demo/remove_method.sh` resets it.

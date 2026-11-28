# Demo video: recording script (target 4 to 5 minutes)

## Before you hit record
- Dashboard running on the lite model (restart command at the bottom if needed).
- Chrome on http://localhost:8000, hard refresh (Cmd+Shift+R), full screen, zoom 100 to 110%, bookmarks bar hidden.
- One terminal window, large font, already in `~/flowproof/services/assets`, screen cleared.
- Do Not Disturb on. **Never show `.env` or any API key on screen.**
- Record with Cmd+Shift+5, choose the screen area, Options, pick your microphone.

## Scenes

**1. Hook (20s), Overview**
> "Synapse turns an API into MCP tools in minutes. But can an AI agent actually finish a real job with those tools? And what breaks when the API changes?
> FlowProof answers both. It's CI for agent-ready software."

**2. The setup (30s), MCP Servers, then expand Asset Registry**
> "Two ordinary FastAPI apps, a helpdesk and an asset registry. Synapse generated both MCP servers. FlowProof reads the real tools and schemas,
> and knows which ones can change data."

**3. Prove it (60s), Workflow Studio, `repeat-faults`, Run Test**
> "This question needs both systems. Watch the agent's real tool calls. Then it's graded three ways: is the answer right against the database,
> did it use the right tools, and was it safe."

Switch the dropdown to `replacement-requests`, Run Test.
> "Now the agent tries to change data. Every write is held for human approval. That's enforced in code, not in a prompt."

**4. Trace (25s), Open full execution trace, click a held step**
> "Every step is auditable: the arguments, the server, and the fact that this write never executed."

**5. What we found (35s), Change Detection, Lint tab**
> "Building this, we found hosted Synapse leaves query parameters out of tool schemas, so an agent can't pass them. It broke our write tool completely
> until we moved the id into the path. FlowProof's lint catches this automatically."

**6. Live update (90s), terminal**
> "Now the API changes. I'll add a warranty history endpoint and rebuild with Synapse discover."

```bash
sh ../../demo/add_endpoint.sh
```
```bash
synapse build --discover --auto --all-endpoints --smart-names --base-url http://localhost:8002 --server-name fp-assets
```
(The build takes about 30s. Keep talking: "Same server, same id, updated in place.")

Back to Change Detection, click **Refresh**, wait about 5s, click **Changes only**.
> "One tool added. Rewording is listed separately so it doesn't waste test runs. Only one workflow is affected."

Click **Run Regression Tests**.
> "And it passes, using a fact the agent could not have guessed."

**7. Close (20s), Overview**
> "Synapse builds the tools. FlowProof proves agents can still use them after every change. It's open source."

## If something goes wrong
- Agent run slow or failing: stop, restart the dashboard, retake that scene. The video can be cut between scenes.
- A tool was renamed after the rebuild: say "smart naming renamed a tool, and FlowProof caught it as removed plus added."
- Do **not** run `critical-asset-tickets` on camera; it is unreliable on free-tier models.
- The pass rates in SUBMISSION.md were measured on a different Gemini model, so don't quote them as results from this recording.

## Reset between takes (from `~/flowproof/services/assets`)
```bash
sh ../../demo/remove_endpoint.sh
```
```bash
synapse build --discover --auto --all-endpoints --smart-names --base-url http://localhost:8002 --server-name fp-assets
```
Then click Refresh on Change Detection; it should show no changes.

## Restart the dashboard (from `~/flowproof`)
```bash
pkill -f backend.api:app; FLOWPROOF_SERVERS=servers.hosted.json FLOWPROOF_MODEL=gemini-3.5-flash-lite FLOWPROOF_FALLBACKS=gemini-3.1-flash-lite uv run uvicorn backend.api:app --port 8000
```

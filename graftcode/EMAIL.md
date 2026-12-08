# Email to Graftcode (draft, not sent)

**To:** contact@graftcode.com
**Subject:** Findings from testing Graftcode's MCP tools with an agent (Node.js, Gateway 1.5.2): quick questions

Hi Graftcode team,

I'm Anant Sharma. I built FlowProof, an open-source tool (MIT) that tests whether an AI agent can complete real workflows through MCP servers, grading each run against database ground truth. I recently pointed it at a small Node.js service exposed through the Graftcode Gateway, following your MCP quick start. I submitted the project through the rewards form, and I'm writing separately because I found a few things you may want to know about before I publish anything.

Setup: Gateway 1.5.2, a Node.js module (6 static methods: tickets, assets, one write action), Docker on an ARM64 Mac, MCP at `/mcp`, an MCP client over streamable HTTP.

What worked well: all six methods became MCP tools within seconds, and parameter names and per-parameter JSDoc descriptions came through into the input schemas. That is better than another MCP generator I tested.

What I ran into (each is reproducible; the repo has the service, scenarios and Dockerfile):
1. `module.exports = ItOps;` made every `tools/call` fail with "Type ItOps not found / Available types: ItOps ...". `module.exports = { ItOps };`, as in your quick start, works. The message was confusing because the type is listed as available.
2. Methods returning arrays or objects came back as "<unsupported value>". The generated outputSchema allows only string, integer or number, so I return JSON text instead.
3. The gateway advertises an outputSchema, but responses carry no structuredContent, so the standard MCP Python client raises "has an output schema but did not return structured content" after the call has already executed.
4. In JavaScript every parameter appears as `required` with the type `["string","integer","number"]`, including parameters documented as optional, so agents tend to fill in filters they should omit.
5. Only the first sentence of a method comment becomes the tool description (a "This changes data." sentence was dropped), and tools carry no read-only/destructive annotations, which agents and clients use for safety.

Questions:
- Are any of these known or documented somewhere I missed (for example the supported way to export classes or return structured data)?
- Is there a newer gateway release or a flag that changes (2) to (4)?
- Would you like the reproduction steps as an issue somewhere in particular?

Repo (branch with the Graftcode work and findings): https://github.com/anantsharma8055/flowproof/tree/graftcode-integration/graftcode

I plan to publish a write-up of this, with the programme disclosure, and I'd rather it be accurate, so I'd gladly correct anything that is a mistake on my side. Thanks for building this, and for any pointers.

Best,
Anant Sharma

#!/bin/sh
# Build and start the service behind the Graftcode Gateway. MCP is served at http://localhost:8090/mcp,
# and the Graftcode Vision portal at http://localhost:8090/GV.  Needs Docker.
cd "$(dirname "$0")"
docker rm -f graftcode_itops >/dev/null 2>&1
docker build --no-cache --pull -t graftcode-itops . && docker run -d -p 8090:80 --name graftcode_itops graftcode-itops

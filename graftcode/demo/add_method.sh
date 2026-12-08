#!/bin/sh
# Live-update demo: add the warrantyHistory method to the service and restart the gateway.
cd "$(dirname "$0")/.." && cp index.warranty.js index.js && sh run.sh

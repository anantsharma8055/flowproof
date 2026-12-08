#!/bin/sh
# Reset: back to the baseline service without warrantyHistory.
cd "$(dirname "$0")/.." && cp index.base.js index.js && sh run.sh

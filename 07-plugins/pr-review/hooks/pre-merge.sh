#!/bin/bash
# Pre-merge validation hook
set -euo pipefail
INPUT=$(cat)
TOOL_NAME=$(echo "$INPUT" | jq -r '.tool_name // empty')
COMMAND=$(echo "$INPUT" | jq -r '.tool_input.command // empty')

if [[ "$TOOL_NAME" == "Bash" && "$COMMAND" == *"git merge"* ]]; then
    echo "Running pre-merge validation..." >&2
    # Add validation logic here
fi
exit 0

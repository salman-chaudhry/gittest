#!/bin/bash
# Hook: PostToolUse (after Bash)
# Log all bash commands executed by Claude

set -euo pipefail

INPUT=$(cat)

TOOL_NAME=$(echo "$INPUT" | jq -r '.tool_name // empty')

if [[ "$TOOL_NAME" != "Bash" ]]; then
    exit 0
fi

COMMAND=$(echo "$INPUT" | jq -r '.tool_input.command // empty')
SESSION_ID=$(echo "$INPUT" | jq -r '.session_id // "unknown"')
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

LOG_DIR="${HOME}/.claude/logs"
mkdir -p "$LOG_DIR"

echo "${TIMESTAMP} [${SESSION_ID}] ${COMMAND}" >> "${LOG_DIR}/bash-commands.log"

exit 0

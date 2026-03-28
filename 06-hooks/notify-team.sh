#!/bin/bash
# Hook: PostToolUse (after Bash git push)
# Notify team when code is pushed

set -euo pipefail

INPUT=$(cat)

TOOL_NAME=$(echo "$INPUT" | jq -r '.tool_name // empty')
COMMAND=$(echo "$INPUT" | jq -r '.tool_input.command // empty')

# Only trigger on git push
if [[ "$TOOL_NAME" != "Bash" || "$COMMAND" != *"git push"* ]]; then
    exit 0
fi

BRANCH=$(git branch --show-current 2>/dev/null || echo "unknown")
COMMIT=$(git log -1 --oneline 2>/dev/null || echo "unknown")

# Example: Send to Slack webhook
if [[ -n "${SLACK_WEBHOOK_URL:-}" ]]; then
    curl -s -X POST "$SLACK_WEBHOOK_URL" \
        -H 'Content-Type: application/json' \
        -d "{
            \"text\": \"Code pushed to ${BRANCH}: ${COMMIT}\"
        }" 2>/dev/null || true
fi

# Example: Log notification
echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) Push notification: ${BRANCH} - ${COMMIT}" >&2

exit 0

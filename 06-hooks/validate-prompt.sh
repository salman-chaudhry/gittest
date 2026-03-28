#!/bin/bash
# Hook: UserPromptSubmit
# Validate user prompts before processing

set -euo pipefail

INPUT=$(cat)

PROMPT=$(echo "$INPUT" | jq -r '.prompt // empty')

# Block prompts that might be harmful
if echo "$PROMPT" | grep -qiE '(delete all|drop database|rm -rf /|format disk)'; then
    echo '{"error": "Blocked: This prompt contains potentially destructive commands. Please be more specific about what you want to modify."}'
    exit 2
fi

# Warn about vague prompts
if [[ ${#PROMPT} -lt 10 ]]; then
    echo "Warning: Very short prompt. Consider being more specific for better results." >&2
fi

exit 0

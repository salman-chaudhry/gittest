#!/bin/bash
# Hook: PostToolUse (after Write/Edit)
# Scan for security issues in modified files

set -euo pipefail

INPUT=$(cat)

TOOL_NAME=$(echo "$INPUT" | jq -r '.tool_name // empty')
FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.file_path // .tool_input.path // empty')

# Only run after file modifications
if [[ "$TOOL_NAME" != "Write" && "$TOOL_NAME" != "Edit" ]]; then
    exit 0
fi

if [[ -z "$FILE_PATH" || ! -f "$FILE_PATH" ]]; then
    exit 0
fi

ISSUES=""

# Check for hardcoded secrets
if grep -nE '(password|secret|api_key|token|private_key)\s*[=:]\s*["\x27][^"\x27]{8,}' "$FILE_PATH" 2>/dev/null; then
    ISSUES="${ISSUES}\n- Possible hardcoded secret detected"
fi

# Check for common vulnerabilities
case "$FILE_PATH" in
    *.js|*.ts)
        # Check for eval usage
        if grep -n 'eval(' "$FILE_PATH" 2>/dev/null; then
            ISSUES="${ISSUES}\n- eval() usage detected (potential code injection)"
        fi
        # Check for innerHTML
        if grep -n 'innerHTML' "$FILE_PATH" 2>/dev/null; then
            ISSUES="${ISSUES}\n- innerHTML usage detected (potential XSS)"
        fi
        ;;
    *.py)
        # Check for unsafe deserialization
        if grep -n 'pickle\.loads\|yaml\.load(' "$FILE_PATH" 2>/dev/null; then
            ISSUES="${ISSUES}\n- Unsafe deserialization detected"
        fi
        ;;
    *.sql)
        # Check for string concatenation in queries
        if grep -n "'+\|\" +" "$FILE_PATH" 2>/dev/null; then
            ISSUES="${ISSUES}\n- Possible SQL injection (string concatenation in query)"
        fi
        ;;
esac

if [[ -n "$ISSUES" ]]; then
    echo "Security warnings in $FILE_PATH:$ISSUES" >&2
fi

exit 0

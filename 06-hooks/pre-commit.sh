#!/bin/bash
# Hook: PreToolUse (before Bash git commit)
# Run tests before allowing commits

set -euo pipefail

INPUT=$(cat)

TOOL_NAME=$(echo "$INPUT" | jq -r '.tool_name // empty')
COMMAND=$(echo "$INPUT" | jq -r '.tool_input.command // empty')

# Only intercept git commit commands
if [[ "$TOOL_NAME" != "Bash" ]]; then
    exit 0
fi

if [[ "$COMMAND" != *"git commit"* ]]; then
    exit 0
fi

# Run tests before allowing commit
echo "Running pre-commit checks..." >&2

# Detect project type and run appropriate tests
if [[ -f "package.json" ]]; then
    npm test 2>&1 || {
        echo '{"error": "Tests failed. Fix failing tests before committing."}'
        exit 2
    }
elif [[ -f "pytest.ini" || -f "setup.py" || -f "pyproject.toml" ]]; then
    python -m pytest 2>&1 || {
        echo '{"error": "Tests failed. Fix failing tests before committing."}'
        exit 2
    }
elif [[ -f "go.mod" ]]; then
    go test ./... 2>&1 || {
        echo '{"error": "Tests failed. Fix failing tests before committing."}'
        exit 2
    }
fi

echo "Pre-commit checks passed." >&2
exit 0

#!/usr/bin/env python3
"""
Hook: PreToolUse
Auto-adapt permission mode based on the tool and context.
Blocks dangerous operations and warns about risky ones.
"""

import json
import sys

# Operations that should always be blocked
BLOCKED_PATTERNS = [
    "rm -rf /",
    "rm -rf ~",
    "mkfs.",
    "dd if=/dev/zero",
    "> /dev/sda",
    "chmod -R 777 /",
]

# Operations that require extra caution
RISKY_PATTERNS = [
    "git push --force",
    "git reset --hard",
    "drop database",
    "drop table",
    "truncate table",
    "rm -rf",
    "sudo rm",
]

def main():
    input_data = json.loads(sys.stdin.read())

    tool_name = input_data.get("tool_name", "")
    tool_input = input_data.get("tool_input", {})

    if tool_name != "Bash":
        return

    command = tool_input.get("command", "")
    command_lower = command.lower()

    # Block dangerous operations
    for pattern in BLOCKED_PATTERNS:
        if pattern in command_lower:
            result = {
                "error": f"Blocked: '{pattern}' is a dangerous operation that could cause irreversible damage."
            }
            print(json.dumps(result))
            sys.exit(2)

    # Warn about risky operations
    for pattern in RISKY_PATTERNS:
        if pattern in command_lower:
            print(
                f"Warning: Risky operation detected: '{pattern}'. Proceeding with caution.",
                file=sys.stderr,
            )
            break

if __name__ == "__main__":
    main()

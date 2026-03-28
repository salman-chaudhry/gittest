#!/usr/bin/env python3
"""
Hook: PostToolUse
Track context window usage across the session.
Simple estimation based on character count.
"""

import json
import os
import sys
from datetime import datetime

def main():
    input_data = json.loads(sys.stdin.read())

    session_id = input_data.get("session_id", "unknown")
    tool_name = input_data.get("tool_name", "unknown")
    tool_input = input_data.get("tool_input", {})

    # Estimate token usage (rough: ~4 chars per token)
    input_chars = len(json.dumps(tool_input))
    estimated_tokens = input_chars // 4

    # Log to tracking file
    log_dir = os.path.expanduser("~/.claude/logs")
    os.makedirs(log_dir, exist_ok=True)

    log_entry = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "session_id": session_id,
        "tool": tool_name,
        "estimated_tokens": estimated_tokens,
    }

    log_path = os.path.join(log_dir, "context-usage.jsonl")
    with open(log_path, "a") as f:
        f.write(json.dumps(log_entry) + "\n")

    # Warn if cumulative usage is high
    total_tokens = 0
    if os.path.exists(log_path):
        with open(log_path) as f:
            for line in f:
                entry = json.loads(line.strip())
                if entry.get("session_id") == session_id:
                    total_tokens += entry.get("estimated_tokens", 0)

    if total_tokens > 100000:
        print(
            f"Warning: Estimated {total_tokens:,} tokens used in this session.",
            file=sys.stderr,
        )

if __name__ == "__main__":
    main()

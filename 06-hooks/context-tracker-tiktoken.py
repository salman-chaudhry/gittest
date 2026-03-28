#!/usr/bin/env python3
"""
Hook: PostToolUse
Track context window usage using tiktoken for accurate token counting.
Requires: pip install tiktoken
"""

import json
import os
import sys
from datetime import datetime

def count_tokens(text: str) -> int:
    """Count tokens using tiktoken if available, fallback to estimation."""
    try:
        import tiktoken
        enc = tiktoken.get_encoding("cl100k_base")
        return len(enc.encode(text))
    except ImportError:
        # Fallback: rough estimation
        return len(text) // 4

def main():
    input_data = json.loads(sys.stdin.read())

    session_id = input_data.get("session_id", "unknown")
    tool_name = input_data.get("tool_name", "unknown")
    tool_input = input_data.get("tool_input", {})

    input_text = json.dumps(tool_input)
    token_count = count_tokens(input_text)

    # Log to tracking file
    log_dir = os.path.expanduser("~/.claude/logs")
    os.makedirs(log_dir, exist_ok=True)

    log_entry = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "session_id": session_id,
        "tool": tool_name,
        "tokens": token_count,
        "method": "tiktoken",
    }

    log_path = os.path.join(log_dir, "context-usage-precise.jsonl")
    with open(log_path, "a") as f:
        f.write(json.dumps(log_entry) + "\n")

    # Calculate session total
    total_tokens = 0
    if os.path.exists(log_path):
        with open(log_path) as f:
            for line in f:
                try:
                    entry = json.loads(line.strip())
                    if entry.get("session_id") == session_id:
                        total_tokens += entry.get("tokens", 0)
                except json.JSONDecodeError:
                    continue

    if total_tokens > 100000:
        print(
            f"Warning: {total_tokens:,} tokens used in this session (tiktoken).",
            file=sys.stderr,
        )

if __name__ == "__main__":
    main()

# Model Context Protocol (MCP)

MCP enables Claude to access external tools, APIs, and real-time data sources.

## Overview

```mermaid
graph LR
    A[Claude Code] --> B[MCP Client]
    B --> C[GitHub Server]
    B --> D[Database Server]
    B --> E[Filesystem Server]
    B --> F[Custom Servers]

    style A fill:#4A90D9,stroke:#333,color:#fff
    style C fill:#333,stroke:#333,color:#fff
    style D fill:#2ECC71,stroke:#333,color:#fff
    style E fill:#E67E22,stroke:#333,color:#fff
    style F fill:#9B59B6,stroke:#333,color:#fff
```

## Key Features

- Real-time access to external services
- Live data synchronization
- Extensible architecture
- Secure authentication (OAuth 2.0)
- Tool-based interactions

## Transport Protocols

| Protocol | Type | Use Case |
|----------|------|----------|
| **HTTP** (Recommended) | Remote | Most MCP servers |
| **Stdio** | Local | Locally running servers |
| **SSE** | Remote | Legacy (deprecated) |
| **WebSocket** | Remote | Persistent connections |

## Setup

Type `/mcp` in Claude Code to discover and configure servers interactively.

## MCP Scopes

| Scope | Location | Shared |
|-------|----------|--------|
| **Local** | `~/.claude.json` (project path) | No |
| **Project** | `.mcp.json` (repository) | Yes (Git) |
| **User** | `~/.claude.json` (global) | No |

## OAuth 2.0 Authentication

Claude Code supports interactive OAuth flows with secure token storage in system keychains.

## Key Capabilities

- **Dynamic Tool Updates**: Supports `list_changed` notifications
- **Tool Search**: Auto-enables when tool descriptions exceed 10% of context
- **MCP Elicitation**: Servers can request structured user input
- **Resources**: Reference via `@server-name:protocol://resource/path`
- **Prompts as Slash Commands**: Access via `/mcp__<server>__<prompt>`

## Example Configs in This Folder

| File | Description |
|------|-------------|
| [github-mcp.json](github-mcp.json) | GitHub integration |
| [database-mcp.json](database-mcp.json) | Database access |
| [filesystem-mcp.json](filesystem-mcp.json) | Filesystem operations |
| [multi-mcp.json](multi-mcp.json) | Multiple servers combined |

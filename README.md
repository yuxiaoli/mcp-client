# MCP Client

This project is a client for the Model Context Protocol (MCP), using `mcp-cli`.

## Setup

This project uses Poetry for package management.

1.  Install dependencies:
    ```bash
    poetry install
    ```
    Note: `mcp-cli` is installed via pip in the poetry environment as it is not yet available on PyPI or has packaging issues with Poetry directly.

2.  Run the client:
    ```bash
    poetry run mcp-client
    ```
    This command runs a wrapper script that automatically loads environment variables from `.env`.

## Configuration

The client is configured to connect to `http://localhost:3000` by default via `server_config.json`.
It is also configured to use **OpenAI** (`gpt-4o`) as the default provider.

```json
{
  "mcpServers": {
    "default": {
      "url": "http://localhost:3000"
    }
  },
  "defaultProvider": "openai",
  "defaultModel": "gpt-4o-mini"
}
```

Environment variables are loaded from `c:\workspace\python\ai\testing\mcp\mcp-client\.env`.

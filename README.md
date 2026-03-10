# EvaWiki MCP Server

Model Context Protocol (MCP) server for integrating with EvaWiki document management system.

## Features

- **Full-text document search**: Search across all EvaWiki documents with support for project filtering
- **Project listing**: Retrieve and browse available EvaWiki projects
- **Markdown conversion**: HTML content is automatically converted to Markdown for better readability
- **Flexible output**: Support for both JSON and YAML response formats

## Installation

```bash
# Install dependencies
uv sync
```

## Configuration

The server can be configured via environment variables or HTTP headers:

| Variable | Header | Description | Default |
|----------|--------|-------------|---------|
| `EVAWIKI_ENDPOINT` | `evawiki-endpoint` | EvaWiki API endpoint | `localhost` |
| `EVAWIKI_TOKEN` | `evawiki-token` | EvaWiki API authentication token | - |
| `CONTENT_RESPONSE_FORMAT` | - | Response format (`json` or `yaml`) | `yaml` |
| `INCLUDE_STRUCTURED_CONTENT` | `include-structured-content` | Include structured content in response | `false` |

## Usage

### Running the server

```bash
# Run with uvicorn
uv run uvicorn evawiki_mcp.main:app --host 127.0.0.1 --port 8082 --path /mcp
```

## MCP Configuration

Add to your MCP client configuration (e.g., Claude Desktop):

```json
{
  "mcpServers": {
    "evawiki-local": {
      "type": "http",
      "url": "http://127.0.0.1:8082/mcp",
      "headers": {
        "evawiki-endpoint": "https://your.evawiki.ru",
        "evawiki-token": "your-token-here"
      }
    }
  }
}
```

## Development

```bash
# Run with auto-reload
uv run uvicorn evawiki_mcp.main:app --host 127.0.0.1 --port 8082 --path /mcp --reload

# Run tests
uv run pytest

# Format code
uv run black .
uv run ruff check .
```

## License

MIT

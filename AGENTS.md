# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

EvaWiki MCP Server is a Model Context Protocol (MCP) server that integrates with EvaWiki document management system. It's built with Python 3.13.5 using FastMCP framework and served as a Starlette HTTP application.

## Development Commands

```bash
# Install dependencies
uv sync

# Run the server (basic)
uv run uvicorn evawiki_mcp.main:app --host 127.0.0.1 --port 8082 --path /mcp

# Run with auto-reload during development
uv run uvicorn evawiki_mcp.main:app --host 127.0.0.1 --port 8082 --path /mcp --reload

# Run tests
uv run pytest

# Format code
uv run black .
uv run ruff check .
```

## Architecture

### Entry Point
- `src/evawiki_mcp/main.py` - Contains `app()` function that returns a StarletteWithLifespan application

### Server Configuration
- `src/evawiki_mcp/server.py` - `create_mcp_server()` builds the FastMCP server instance and registers all tools
- Tools are registered with `mcp_adapter()` wrapper for consistent error handling and response formatting

### Service Layer
- `src/evawiki_mcp/services/config.py` - Settings management using pydantic-settings
  - Environment variables: `EVAWIKI_ENDPOINT`, `EVAWIKI_TOKEN`, `CONTENT_RESPONSE_FORMAT`, `INCLUDE_STRUCTURED_CONTENT`
  - Headers override: `evawiki-endpoint`, `evawiki-token`, `include-structured-content`
- `src/evawiki_mcp/services/evawiki.py` - `get_api_client()` provides configured EvaWiki API client

### Tool Organization
Tools are organized by domain under `src/evawiki_mcp/tools/`:
- `document/` - Document-related operations (fulltext search, get by id/code, list)
- `project/` - Project-related operations (list projects)
- `_models.py` - Pydantic models for response data
- `utils.py` - Shared utilities including `mcp_adapter()` wrapper

### Tool Convention
Each tool function returns a tuple of `(text_response, structured_data)` where:
- `text_response` is a human-readable description
- `structured_data` is a dict/Pydantic model for the MCP `structuredContent` field
- The `mcp_adapter()` wrapper handles conversion to `CallToolResult`

### Response Format
- Supports JSON or YAML output via `CONTENT_RESPONSE_FORMAT` setting (default: yaml)
- HTML content from EvaWiki is automatically converted to Markdown using `markdownify`
- Response formatting handled by `dumps_content()` in `tools/utils.py`

### MCP Tool Names
Registered tools follow naming convention: `evawiki_{entity}_{action}`
- `evawiki_document_fulltextsearch` - Full-text search across documents
- `evawiki_documents_search` - List/filter documents
- `evawiki_document_get_by_code` - Get document by code
- `evawiki_document_get_by_id` - Get document by ID
- `evawiki_projects_read` - List all available projects

from fastmcp.server.http import StarletteWithLifespan

from evawiki_mcp.server import create_mcp_server


def app() -> StarletteWithLifespan:
    """Создает экземпляр Starlette-приложения с MCP-инструментами.

    Returns:

        StarletteWithLifespan: Starlette application instance with MCP tools.

    """
    mcp = create_mcp_server()
    return mcp.http_app()


if __name__ == "__main__":
    app()

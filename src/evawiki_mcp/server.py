from fastmcp import FastMCP
from fastmcp.resources.resource import Resource

from evawiki_mcp.tools.document.full_text_search import document_fulltext_search
from evawiki_mcp.tools.document.get import get_document_by_id, get_document_by_code
from evawiki_mcp.tools.document.list import list_documents
from evawiki_mcp.tools.project.project_list import project_list
from evawiki_mcp.tools.utils import mcp_adapter


def create_mcp_server() -> FastMCP:
    """Создает и настраивает MCP-сервер для взаимодействия с EvaWiki.

    Returns:
        FastMCP: Configured MCP server instance.

    """
    server = FastMCP("evawiki-server")

    # документы
    server.tool(name="evawiki_document_fulltextsearch", tags={"read"}, name_or_fn=mcp_adapter(document_fulltext_search))
    server.tool(name="evawiki_documents_search", tags={"read"}, name_or_fn=mcp_adapter(list_documents))
    server.tool(name="evawiki_document_get_by_code", tags={"read"}, name_or_fn=mcp_adapter(get_document_by_code))
    server.tool(name="evawiki_document_get_by_id", tags={"read"}, name_or_fn=mcp_adapter(get_document_by_id))




    # проекты
    server.tool(name="evawiki_projects_read", tags={"read"}, name_or_fn=mcp_adapter(project_list))

    # # Подключаем api
    # register_routes(server)
    #
    # # Подключаем resources
    # register_resources(server)
    # server.add_resource(
    #     Resource.from_function(
    #         uri="help://aql-syntax",
    #         name="AQL Syntax Reference",
    #         description="Comprehensive guide for Allure Query Language",
    #         fn=aql_syntax_resource,
    #         mime_type="text/markdown",
    #     )
    # )
    return server

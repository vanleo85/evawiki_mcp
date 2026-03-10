from evawiki_client import CmfDocumentGetRequest, CmfDocumentGetRequestKwargs
from mcp.types import CallToolResult
from pydantic import Field

from evawiki_mcp.services.evawiki import get_api_client
from evawiki_mcp.tools.utils import process_response, dumps_content
from evawiki_mcp.tools.document._models import DocumentInfo, DocumentList


def get_document_by_code(code: str = Field(..., description="Код документа")) -> CallToolResult:
    return get_document_impl(["code", "=", code])


def get_document_by_id(id: str = Field(..., description="Идентификатор документа")) -> CallToolResult:
    return get_document_impl(["id", "=", id])


def get_document_impl(filter: list):
    api_instance = get_api_client()

    kwargs = CmfDocumentGetRequestKwargs(fields=["project_id", "text"], filter=filter)
    request = CmfDocumentGetRequest(kwargs=kwargs)
    response = api_instance.cmf_document_get_without_preload_content(cmf_document_get_request=request)
    data: dict = process_response(response, dict)

    model = build_model_from_response_data(data)
    model_data = model.model_dump(exclude_none=True)
    return dumps_content(model_data), model_data


def build_model_from_response_data(data: list[dict]) -> DocumentInfo:
    return DocumentInfo(**data)




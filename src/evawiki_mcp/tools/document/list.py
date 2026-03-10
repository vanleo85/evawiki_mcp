from evawiki_client import CmfDocumentGetRequest, CmfDocumentGetRequestKwargs, CmfDocumentListRequestKwargs
from mcp.types import CallToolResult
from pydantic import Field

from evawiki_mcp.services.evawiki import get_api_client
from evawiki_mcp.tools.utils import process_response, dumps_content
from evawiki_mcp.tools.document._models import DocumentInfo, DocumentList
from evawiki_client.models.cmf_document_list_request import CmfDocumentListRequest

def list_documents(name_filter: str | None = Field(default=None, description="Фильтрация по имени документов"),
                    text_filter: str | None = Field(default=None, description="Фильтрация по тексту документов")) -> CallToolResult:
    filter = []
    if name_filter:
        filter.extend(["name", "LIKE", f'%{name_filter}%'])
    elif text_filter:
        filter.extend(["text", "LIKE", f'%{text_filter}%'])
    if not filter:
        raise ValueError("name_filter or text_filter is required")

    api_instance = get_api_client()

    kwargs = CmfDocumentListRequestKwargs(filter=filter)
    request = CmfDocumentListRequest(kwargs=kwargs)
    response = api_instance.cmf_document_list_without_preload_content(cmf_document_list_request=request)
    data: list[dict] = process_response(response, list[dict])

    model = build_model_from_response_data(data)
    model_data = model.model_dump(exclude_none=True)
    return dumps_content(model_data), model_data


def build_model_from_response_data(data_list: list[dict]) -> DocumentList:
    l = []
    for data in data_list:
        l.append(DocumentInfo(**data))
    return DocumentList(documents=l)



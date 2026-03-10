from evawiki_client import CmfFullSearchFulltextSearchRequest, CmfDocumentListRequestKwargs, \
    CmfFullSearchFulltextSearchRequestKwargs
from mcp.types import CallToolResult
from pydantic import BaseModel, Field, field_validator
from markdownify import markdownify as md

from evawiki_mcp.services.evawiki import get_api_client
from evawiki_mcp.tools.document._models import DocumentInfo, DocumentList
from evawiki_mcp.tools.utils import process_response, dumps_content


def document_fulltext_search(query: str = Field(..., description="Поисковая строка"),
                             project_id: str | None = Field(default=None, description="Идентификатор проекта, в котором выполнять поиск"),
                             size: int = Field(default=10, description="Максимальное количество результатов в выборке, по умолчанию 10")) -> CallToolResult:






    api_instance = get_api_client()

    args = ["CmfDocument", "ANY", query]

    kwargs = CmfFullSearchFulltextSearchRequestKwargs(fields=["parent_id"], slice=[0, size])
    if project_id:
        kwargs.parent_id=project_id
    request = CmfFullSearchFulltextSearchRequest(args=args, kwargs=kwargs)

    response = api_instance.cmf_full_search_fulltext_search_without_preload_content(cmf_full_search_fulltext_search_request=request)
    data: list[dict] = process_response(response, list[dict])

    model = build_model_from_response_data(data)
    model_data = model.model_dump(exclude_none=True)
    return f'По запросу \"{query}\" найдено {len(model.documents)} документов: \n {dumps_content(model_data)}', model_data


def build_model_from_response_data(data_list: list[dict]) -> DocumentList:
    l = []
    for data in data_list:
        l.append(DocumentInfo(**data, project_id=data.get("parent_id")))
    return DocumentList(documents=l)




from evawiki_client import CmfProjectListRequest, CmfTaskListRequestKwargs
from mcp.types import CallToolResult
from pydantic import BaseModel, Field

from evawiki_mcp.services.evawiki import get_api_client
from evawiki_mcp.tools.utils import process_response, dumps_content


class ProjectInfo(BaseModel):
    id: str = Field(..., description="Идентификатор проекта")
    code: str = Field(..., description="Код проекта")
    name: str = Field(..., description="Заголовок проекта")

class ProjectList(BaseModel):
    projects: list[ProjectInfo] = Field(default_factory=list)


def project_list() -> CallToolResult:
    """
     Получить список всех доступних проектов EvaWiki.

     USE THIS TOOL WHEN:
     - Вам нужно получить ID или код проекта для использования в других методах
     - Необходимо проверить доступность конкретного проекта
     - Требуется выбрать проект для поиска документов или выполнения операций

     INPUT GUIDELINES:
     - Метод не требует входных параметров
     - Возвращает все проекты, доступные текущему пользователю

     BEHAVIOR:
     - Возвращает только базовые поля: id, code, name
     - Количество проектов указывается в преамбуле ответа
     - Пустой список означает, что у пользователя нет доступных проектов (это не ошибка)

     LIMITATIONS & ERRORS:
     - 401 Unauthorized: Недействительный или просроченный API токен
     - Если API не отвечает, проверьте соединение с сервером EvaWiki

     EXAMPLE CALL:
     ```json
     {}
     ```

     Args:
         Нет входных параметров

     Returns:
         str: Кортеж из (текстовое_описание, словарь_данных)
             - Текст содержит количество проектов
             - Словарь содержит ключ "projects" со списком объектов:
                 - id (str): Уникальный идентификатор проекта
                 - code (str): Код проекта для использования в API
                 - name (str): Название проекта на русском
     """
    api_instance = get_api_client()
    request = CmfProjectListRequest(kwargs=CmfTaskListRequestKwargs(fields=["id", "code", "name"]))
    response = api_instance.cmf_project_list_without_preload_content(cmf_project_list_request=request)
    data: list[dict] = process_response(response, list[dict])

    model = build_model_from_response_data(data)
    model_data = model.model_dump(exclude_none=True)
    return f'Найдено {len(model.projects)} проектов: \n {dumps_content(model_data)}', model_data


def build_model_from_response_data(data_list: list[dict]) -> ProjectList:
    l = []
    for data in data_list:
        l.append(ProjectInfo(**data))
    return ProjectList(projects=l)




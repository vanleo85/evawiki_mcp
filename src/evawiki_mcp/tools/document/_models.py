from pydantic import BaseModel, Field, field_validator
from markdownify import markdownify as md

class DocumentInfo(BaseModel):
    id: str = Field(..., description="Идентификатор документа")
    name: str = Field(..., description="Заголовок документа")
    code: str = Field(..., description="Код документа")
    headline: str | None = Field(default=None, description="Описание документа")
    label: str | None = Field(default=None, description="Метка документа")
    rank: float | None = Field(default=None, description="Ранг документа")
    age_days: str | None = Field(default=None, description="Возраст документа")
    text: str | None = Field(default=None, description="Содержимое документа")
    project_id: str | None = Field(default=None, description="Идентификатор проекта")

    @field_validator('text')
    @classmethod
    def html_to_markdown(cls, v):
        if isinstance(v, str) and "<" in v and ">" in v:
            return md(v, strip=['script', 'style'], heading_style="ATX")
        return v

class DocumentList(BaseModel):
    documents: list[DocumentInfo] = Field(default_factory=list)



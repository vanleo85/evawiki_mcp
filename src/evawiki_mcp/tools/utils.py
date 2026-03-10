import functools
import json
from typing import Any, Callable, Type, TypeVar, get_origin

import yaml
from fastmcp.exceptions import ToolError
from fastmcp.server.dependencies import get_http_headers
from mcp.types import CallToolResult, TextContent
from pydantic import BaseModel, Field, TypeAdapter, ValidationError

from evawiki_mcp.services.config import app_settings


class StatusDto(BaseModel):
    status: str = Field(default="ok", description="Статус выполнения метода")
    message: str | None = Field(default=None, description="Подробные сведения с результатами выполнения метода")


class IndentDumper(yaml.Dumper):
    def increase_indent(self, flow=False, indentless=False):
        return super(IndentDumper, self).increase_indent(flow, False)


T = TypeVar("T")


def dumps_content(model: dict[Any, Any], include_decoration: bool = True) -> str:
    if app_settings.content_response_format == "json":
        dump_str = dumps_to_json(model)
        return f"```json\n{dump_str}\n```" if include_decoration else dump_str
    elif app_settings.content_response_format == "yaml":
        dump_str = dumps_to_yaml(model)
        return f"```yaml\n{dump_str}\n```" if include_decoration else dump_str
    return ""


def dumps_to_yaml(model: dict[Any, Any]) -> str:
    return yaml.dump(
        model, allow_unicode=True, sort_keys=False, default_flow_style=False, indent=2, Dumper=IndentDumper
    )


def dumps_to_json(model: dict[Any, Any]) -> str:
    return TypeAdapter(dict).dump_json(model, indent=2).decode()


def process_response(response, model_class: Type[T]) -> T | str:
    """Универсальный метод для валидации JSON в любую модель Pydantic."""
    raw_data = raise_response_data(response=response)
    try:
        result_data = TypeAdapter(dict).validate_json(raw_data).get("result", {})
        if model_class != dict:
            return TypeAdapter(model_class).validate_python(result_data)
        return result_data
    except (ValidationError, AttributeError) as e:
        if hasattr(model_class, "from_json") and not get_origin(model_class):
            return model_class.from_json(raw_data)
        raise RuntimeError(f"Validation Error: {str(e)}")


def raise_response_data(response) -> str:
    raw_data = response.data.decode("utf-8") if response.data else "{}"
    result_data = TypeAdapter(dict).validate_json(raw_data)
    if 200 <= response.status <= 299 and not result_data.get("error"):
        return raw_data
    try:
        error_data = result_data.get("error", {})
        message = error_data.get("message", "Unknown error")
        status_code = error_data.get("code", response.status)
    except json.JSONDecodeError:
        message = raw_data
        status_code = response.status
    raise RuntimeError(f"Error [{status_code}]: {message}")


def mcp_adapter(logic_func: Callable):
    @functools.wraps(logic_func)
    def wrapper(*args, **kwargs) -> CallToolResult:
        try:
            result = logic_func(*args, **kwargs)

            if isinstance(result, tuple):
                structured_result = result[1]
                content = result[0]
            else:
                structured_result = result
                content = "Tool call execution passed"

            structured_data = (
                structured_result.model_dump() if hasattr(structured_result, "model_dump") else structured_result
            )

            headers = get_http_headers()
            structured_content_included = (headers.get("include-structured-content", "false").lower() == "true"
                                           or app_settings.include_structured_content)

            return CallToolResult(
                content=[TextContent(type="text", text=content)], structuredContent=structured_data if structured_content_included else {}, isError=False
            )

        except ValidationError as e:
            short_error = "; ".join([f"{'.'.join(err['loc'])}: {err['msg']}" for err in e.errors()])
            return CallToolResult(
                content=[TextContent(type="text", text=f"Validation error: {short_error}")], isError=True
            )
        except ToolError as e:
            return CallToolResult(content=[TextContent(type="text", text=str(e))], isError=True)
        except PermissionError as e:
            return CallToolResult(content=[TextContent(type="text", text=f"Call rejected: {str(e)}")], isError=True)
        except Exception as e:
            return CallToolResult(content=[TextContent(type="text", text=f"Error occured: {str(e)}")], isError=True)

    return wrapper

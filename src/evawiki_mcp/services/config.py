import os
from pathlib import Path
from typing import Literal, Optional
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    evawiki_endpoint: Optional[str] = "localhost"
    evawiki_token: Optional[str] = "no value provided"
    content_response_format: Literal["yaml", "json"] = "yaml"
    include_structured_content: bool = False

    model_config = SettingsConfigDict(env_file_encoding="utf-8",
                                      extra="ignore",
                                      validate_default=False
                                      )

file_name = os.getenv("APP_CONFIG_FILE", ".env")
app_settings = Settings(_env_file=f"{Path(__file__).resolve().parents[3]}/{file_name}")
print(app_settings.model_dump())


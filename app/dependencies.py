from functools import lru_cache

from langchain_openai import ChatOpenAI
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """?섍꼍蹂??湲곕컲 ?ㅼ젙.

    .env ?뚯씪???덉쑝硫??먮룞 濡쒕뱶?⑸땲??
    """

    openai_api_key: str
    model_name: str = "gpt-5-nano"
    port: int = 8000
    request_timeout: float = 30.0

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )


@lru_cache
def get_settings() -> Settings:
    """Settings 媛앹껜??泥??몄텧 ??1?뚮쭔 ?앹꽦?⑸땲??"""
    return Settings()

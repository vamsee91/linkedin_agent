import os
from dataclasses import dataclass

from dotenv import load_dotenv


load_dotenv()


@dataclass(frozen=True)
class Settings:
    openai_api_key: str
    openai_model: str
    linkedin_access_token: str
    linkedin_person_urn: str | None
    linkedin_api_version: str
    db_path: str



def get_settings() -> Settings:
    return Settings(
        openai_api_key=os.getenv("OPENAI_API_KEY", ""),
        openai_model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
        linkedin_access_token=os.getenv("LINKEDIN_ACCESS_TOKEN", ""),
        linkedin_person_urn=os.getenv("LINKEDIN_PERSON_URN"),
        linkedin_api_version=os.getenv("LINKEDIN_API_VERSION", "202502"),
        db_path=os.getenv("AGENT_DB_PATH", "linkedin_agent.db"),
    )

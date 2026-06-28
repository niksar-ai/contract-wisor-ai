import os

from dotenv import load_dotenv
from pydantic import BaseConfig
import logging

load_dotenv()


class GlobalConfig(BaseConfig):
    
    title: str = os.environ.get("TITLE")
    version: str = "1.0.0"
    description: str = os.environ.get("DESCRIPTION")
    openapi_prefix: str = os.environ.get("OPENAPI_PREFIX")
    docs_url: str = "/docs"
    redoc_url: str = "/redoc"
    openapi_url: str = "/openapi.json"
    api_prefix: str = "/api/cwai"
    debug: bool = os.environ.get("DEBUG")
    postgres_user: str = os.environ.get("POSTGRES_USER")
    postgres_password: str = os.environ.get("POSTGRES_PASSWORD")
    postgres_server: str = os.environ.get("POSTGRES_SERVER")
    
    postgres_port: int = int(os.environ.get("POSTGRES_PORT"))
    postgres_db: str = os.environ.get("POSTGRES_DB")
    postgres_db_tests: str = os.environ.get("POSTGRES_DB_TESTS")
    db_echo_log: bool = True if os.environ.get("DEBUG") == "True" else False
    chromadb_host: str = os.environ.get("CHROMADB_HOST")
    chromadb_port: str = os.environ.get("CHROMADB_PORT")
    chromadb_collection: str = os.environ.get("CHROMADB_COLLECTION")
    temporal_address: str = os.environ.get("TEMPORAL_ADDRESS") #ip:port post usually 7233
    openai_api_key: str = os.environ.get("OPENAI_API_KEY")
    openai_org_id: str = os.environ.get("OPENAI_ORG_ID")
    openai_project_id: str = os.environ.get("OPENAI_PROJECT_ID")
    
    
    
    # postgres_server: str = '192.0.2.10'
    # postgres_user: str = "temporal"
    # postgres_password: str = "temporal"
    # postgres_db: str = "contractwisor"



    @property
    def sync_database_url(self) -> str:
        return f"postgresql://{self.postgres_user}:{self.postgres_password}@{self.postgres_server}:{self.postgres_port}/{self.postgres_db}"

    @property
    def async_database_url(self) -> str:
        return f"postgresql+asyncpg://{self.postgres_user}:{self.postgres_password}@{self.postgres_server}:{self.postgres_port}/{self.postgres_db}"

    @property
    def db_config(self) -> str:
        return f"dbname={self.postgres_db} user={self.postgres_user} password={self.postgres_password} host={self.postgres_server} port={self.postgres_port}"


settings = GlobalConfig()
if settings.debug:
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    logger.info(f"settings.postgres_user: {settings.postgres_user}")
    logger.info(f"settings.postgres_password: {settings.postgres_password}")
    logger.info(f"settings.postgres_db: {settings.postgres_db}")
    logger.info(f"settings.postgres_server: {settings.postgres_server}")
    logger.info(f"settings.sync_database_url: {settings.sync_database_url}")
    logger.info(f"settings.async_database_url: {settings.async_database_url}")
    logger.info(f"settings.db_config: {settings.db_config}")
    logger.info(f"settings.temporal_address: {settings.temporal_address}")
    logger.info(f"settings.chromadb_host: {settings.chromadb_host}")
    logger.info(f"settings.chromadb_port: {settings.chromadb_port}")
    logger.info(f"settings.chromadb_collection: {settings.chromadb_collection}")
    logger.info(f"settings.openapi_prefix: {settings.openapi_prefix}")
    logger.info(f"settings.docs_url: {settings.docs_url}")
    logger.info(f"settings.redoc_url: {settings.redoc_url}")
    logger.info(f"settings.openapi_url: {settings.openapi_url}")
    logger.info(f"settings.api_prefix: {settings.api_prefix}")
    logger.info(f"settings.debug: {settings.debug}")
    logger.info(f"settings.title: {settings.title}")
    logger.info(f"settings.version: {settings.version}")
    logger.info(f"settings.description: {settings.description}")
    logger.info(f"settings.postgres_port: {settings.postgres_port}")
    logger.info(f"settings.db_echo_log: {settings.db_echo_log}")
    logger.info(f"settings.postgres_db_tests: {settings.postgres_db_tests}")
    
    
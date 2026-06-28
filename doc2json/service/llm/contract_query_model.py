import json
from enum import Enum
from pydantic.dataclasses import dataclass
from pydantic import BaseModel, Field
from pydantic.config import ConfigDict

from doc2json.schemas.schema_documents import DocumentRead


class ContractQueryVersionMeta(Enum):
    LLM_PROVIDER = "llm-provider"


class ContractQueryVersionTag(Enum):
    openapi = "ai"
    local = "local-llm"
    cloud = "cloud-llm"
    

class ContractQueryVersion(BaseModel):
    version: str
    tags: list[str]
    meta: dict[str,str]
    answer: str
    

class ContractQuery(BaseModel):
    question_text: str
    id: int
    code: str
    answers: list[ContractQueryVersion]

class QueryModel(BaseModel):
    queries: list[ContractQuery]

class QueriesLoader:
    @staticmethod
    def load_queries_from_json_file() -> list[ContractQuery]:
        with open(f"{__file__}.json") as f:
            data = json.load(f)
            queries = [ContractQuery(**query) for query in data]
            return queries
        

class ContractQueryModel(QueryModel):
    model_config = ConfigDict(title='ContractQueryModel')
    document_name: str
    

class ContractQueryModelLoader:
    @staticmethod
    def from_document(doc: DocumentRead) -> ContractQueryModel:
        return ContractQueryModel(
            document_name=doc.name,
            queries=QueriesLoader.load_queries_from_json_file()
        )
    



from curses import meta
import json
from pyparsing import C
from doc2json.service.llm import map_reduce, stuff_prompt
from doc2json.service.llm.contract_query_model import ContractQuery, ContractQueryModel, ContractQueryModelLoader, ContractQueryVersion, ContractQueryVersionMeta, ContractQueryVersionTag
from doc2json.service.service_chroma import service_chroma
from doc2json.schemas.schema_documents import DocumentRead

from uuid import UUID
import logging
from doc2json.service.service_document import DocumentService
from kink import inject, di


from langchain.chains.summarize import load_summarize_chain
from langchain_openai import OpenAI
from langchain.prompts.prompt import PromptTemplate
from langchain.chains.qa_with_sources import load_qa_with_sources_chain
from langchain.chains import ConversationalRetrievalChain, LLMChain

from doc2json.service.wisor_v1 import service_wisor_v1
from doc2json.service.wisor_v2 import service_wisor_v2


@inject()
class service_wisor:
    logger = logging.getLogger(__name__)

    @inject
    def __init__(self,  doc_service: DocumentService, visor_v1: service_wisor_v1, visor_v2: service_wisor_v2):
        self.logger = logging.getLogger(__name__)
        self.doc_service = doc_service
        self.visor_v1 = visor_v1
        self.visor_v2 = visor_v2

    async def __analyze(self, doc_id: UUID) -> ContractQueryModel:
        doc: DocumentRead = await self.doc_service.get_document(document_id=doc_id)
        query1: ContractQueryModel = ContractQueryModelLoader.from_document(doc)
        query2 = self.visor_v2.analyze(doc=doc, query=query1)
        query3 = self.visor_v1.analyze(doc=doc, query=query2)
        return query3
        
    async def analyze(self, doc_id: UUID) -> ContractQueryModel:
        result = await self.__analyze(doc_id=doc_id)
        model_json = result.model_dump_json()
        result_json = json.loads(model_json)
        return json.dumps(result_json,ensure_ascii=False, indent=None)

from curses import meta
from pyparsing import C
from doc2json.service.embeddor import emdedor
from doc2json.service.llm.contract_query_model import ContractQuery, ContractQueryModel, ContractQueryModelLoader, ContractQueryVersion, ContractQueryVersionMeta, ContractQueryVersionTag
from doc2json.schemas.schema_documents import DocumentRead

import logging
from doc2json.service.service_document import DocumentService
from kink import inject, di

from langchain.chains.summarize import load_summarize_chain
from langchain_openai import OpenAI
from langchain.prompts.prompt import PromptTemplate
from langchain.chains.qa_with_sources import load_qa_with_sources_chain
from langchain.chains import ConversationalRetrievalChain, LLMChain
from doc2json.core.config import settings
from openai import OpenAI


@inject()
class service_wisor_v2:
    logger = logging.getLogger(__name__)

    @inject
    def __init__(self, doc_service: DocumentService, emdedor_service: emdedor):
        self.client = OpenAI(api_key=settings.openai_api_key, organization=settings.openai_org_id, project=settings.openai_project_id)
        self.doc_service = doc_service
        self.emdedor_service = emdedor_service
        self.logger = logging.getLogger(__name__)

    def complete(self, system_prompt, user_prompt):
        messages = [ # Change the prompt parameter to messages parameter
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
        ]
        completion = self.client.chat.completions.create(
            model='gpt-3.5-turbo',
            messages=messages,
            temperature=0,
            max_tokens=200,
        )
        return completion
        

    def ask(self, doc_text, user_prompt):
        system_prompt = "You are an assistant that returns only JSON objects with the requested information."
        user_prompt = f"""
        {user_prompt}
        
        '''
        {doc_text}
        '''
        """
        response = self.complete(system_prompt, user_prompt)
        return response.choices[0].message.content

    def complete(self, system_prompt, user_prompt):
        messages = [ # Change the prompt parameter to messages parameter
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
        ]
        completion = self.client.chat.completions.create(
            model='gpt-3.5-turbo',
            messages=messages,
            temperature=0,
            max_tokens=200,
        )
        return completion

    def __analyze_openai(self, doc_text:str, query: ContractQueryModel) -> ContractQueryModel:
        version: str = "full-doc-openai"
        tags: list[str] = [ContractQueryVersionTag.openapi.name, ContractQueryVersionTag.cloud.name]
        meta: dict[str] = {ContractQueryVersionMeta.LLM_PROVIDER.name: "openai"}
        questions: list[ContractQuery] =  query.queries
        for q in questions:
            answer = self.ask(doc_text=doc_text,user_prompt = q.question_text)
            self.logger.info(f"version: {version} tags: {tags}  answer: {answer}  meta: {meta} ")
            query_version: ContractQueryVersion = ContractQueryVersion(version=version, tags=tags, answer=answer, meta=meta)
            q.answers.append(query_version)
        return query
        
    def __analyze(self, doc:DocumentRead, query: ContractQueryModelLoader) -> ContractQueryModel:
        doc_text = self.emdedor_service.get_text_from_doc(doc=doc)
        query = self.__analyze_openai(doc_text, query=query)
        return query
        
    def analyze(self, doc:DocumentRead, query: ContractQueryModelLoader) -> ContractQueryModel:
        return self.__analyze(doc=doc, query=query)
        

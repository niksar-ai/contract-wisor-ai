from curses import meta
from langchain.chains.combine_documents.base import BaseCombineDocumentsChain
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
from langchain_core.vectorstores import VectorStoreRetriever
from langchain.chains import ConversationalRetrievalChain, LLMChain


@inject()
class service_wisor_v1:
    logger = logging.getLogger(__name__)

    @inject
    def __init__(self, doc_service: DocumentService, chroma_service: service_chroma):
        self.doc_service = doc_service
        self.chroma_service = chroma_service
        self.logger = logging.getLogger(__name__)

    def ask(self, question: str, qa_chain):
        answer = qa_chain.invoke({
            "question": question,
            "chat_history": []
        })["answer"]
        return answer
        
    def __analyze_by_llm(self, retriever: VectorStoreRetriever, query: ContractQueryModel, llm: BaseCombineDocumentsChain, version: str, tags: list[str], meta: dict[str]) -> ContractQueryModel:

        template = """You are a lawyer who is an expert in Commercial Contracts. You are responsible for answering questions about the Commercial Contract.
         You are given excerpts from a long commercial contract and a question. Answer in a conversational style. If you don't know the answer, say "Hmm, I'm not sure."
            If the question is not related to the Commercial Contract, state that you only answer questions related to the Commercial Contract.
            Question: {question}
        =========
        {context}
        =========
        Answer Text:"""
        prompt = PromptTemplate(template=template, input_variables=["question", "context"])
        question_generator_chain = LLMChain(llm=llm, prompt=prompt)
        qa_chain = ConversationalRetrievalChain(
            retriever=retriever,
            question_generator=question_generator_chain,
            combine_docs_chain=llm,
        )
        questions: list[ContractQuery] =  query.queries
        for q in questions:
            answer = self.ask(q.question_text, qa_chain)
            self.logger.info(f"version: {version} tags: {tags}  answer: {answer}  meta: {meta} ")
            query_version: ContractQueryVersion = ContractQueryVersion(version=version, tags=tags, answer=answer, meta=meta)
            q.answers.append(query_version)
        return query
        
    def __analyze(self, doc:DocumentRead, query: ContractQueryModelLoader) -> ContractQueryModel:
        tags: list[str] = [ContractQueryVersionTag.openapi.name, ContractQueryVersionTag.cloud.name]
        meta: dict[str] = {ContractQueryVersionMeta.LLM_PROVIDER.name: "openai"}
        retriever = self.chroma_service.get_document_as_retriever(doc_id=doc.id)
        llm = OpenAI(temperature=0)
        doc_chain_map_reduce = load_qa_with_sources_chain(llm,
                                                          chain_type="map_reduce",
                                                          verbose=True,
                                                          question_prompt=map_reduce.QUESTION_PROMPT,
                                                          combine_prompt=map_reduce.COMBINE_PROMPT,
                                                          document_prompt=map_reduce.EXAMPLE_PROMPT,
                                                          token_max=10000)
        doc_chain_stuff = load_qa_with_sources_chain(llm,
                                                     chain_type="stuff",
                                                     verbose=True,
                                                     prompt=stuff_prompt.PROMPT,
                                                     document_prompt=stuff_prompt.EXAMPLE_PROMPT)
        query = self.__analyze_by_llm(query=query, retriever=retriever, llm=doc_chain_map_reduce, version="map_reduce", tags=tags, meta=meta )
        query = self.__analyze_by_llm(query=query, retriever=retriever, llm=doc_chain_stuff, version="stuff", tags=tags, meta=meta )
        return query
        
    def analyze(self, doc:DocumentRead, query: ContractQueryModelLoader) -> ContractQueryModel:
        return self.__analyze(doc=doc, query=query)
        




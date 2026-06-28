from typing import List
import uuid
from doc2json.service.llm_service import service_llm
from doc2json.service.service_document import DocumentService
from doc2json.core.config import settings
import logging
from uuid import UUID


from langchain_core.documents import Document
from unstructured.documents.elements import Element

import chromadb
from chromadb.api import ClientAPI
from chromadb.config import DEFAULT_TENANT, DEFAULT_DATABASE, Settings
from chromadb.api.models.Collection import Collection

from langchain_core.vectorstores import VectorStoreRetriever
from langchain_chroma.vectorstores import Chroma




from kink import inject

@inject()
class service_chroma:
    logger = logging.getLogger(__name__)
    client: ClientAPI = None
    vector_store: Chroma = None
    
    @inject
    def __init__(self, doc_service: DocumentService, llm_service: service_llm):
        self.doc_service = doc_service
        self.llm_service = llm_service
    
    def get_client(self) -> ClientAPI:
        if(self.client is None):
            self.client = chromadb.HttpClient(
            host=settings.chromadb_host,
            port=settings.chromadb_port,
            ssl=False,
            headers=None,
            settings=Settings(),
            tenant=DEFAULT_TENANT,
            database=DEFAULT_DATABASE,
        )
        return self.client
    def get_vectorstore(self) -> Chroma:
        if(self.vector_store is None):
            self.vector_store = Chroma(client=self.get_client(), collection_name=settings.chromadb_collection, embedding_function=self.llm_service.get_embeddings())
        return self.vector_store
            

    def add_documents_vector_store(self, documents: List[Document]) -> List[str]:
        # uuids = [str(uuid.uuid4()) for _ in range(len(documents))]
        self.get_client().get_or_create_collection(name=settings.chromadb_collection)
        retVal = self.get_vectorstore().add_documents(documents=documents)
        return retVal
    
    def get_document_from_chroma_collection_as_query_result_filtered_by_source_doc_id(self,doc_id: UUID) -> str:
        col:Collection = self.get_client().get_collection(name=settings.chromadb_collection)
        count =col.count()
        metadata = col.metadata
        result: chromadb.GetResult = col.peek()
        ids = result['ids']
        for i in ids:
            it = col.get(ids=i)
            self.logger.info(f"it {it}")

        return count

    
    def get_doc(self,doc_id: UUID) -> str:
        col:Collection = self.get_client().get_collection(collection_name=settings.chromadb_collection)
        col.get_document(doc_id=doc_id)
        doc = self.get_vectorstore().get_document(doc_id=doc_id)
        return doc


    async def embed(self, job_id: str, doc_id: UUID) -> str:
        jsonFilePath = await self.doc_service.retrieve_text_content_as_file(doc_id=doc_id)
        elements: list[Element] = self.get_elemnents_from_json(jsonFilePath)
        documents: List[Document] = self.elements_to_docs(self.get_as_chunk(elements), source_doc_id=doc_id.hex)
        uuids = [str(uuid.uuid4()) for _ in range(len(documents))]
        retVal = self.get_vectorstore().add_documents(documents=documents, ids=uuids)
        return retVal
    
    def get_document_as_retriever(self, doc_id: UUID) -> VectorStoreRetriever:
        retriever: VectorStoreRetriever = self.get_vectorstore().as_retriever(
            search_kwargs={'filter': {'source_doc_id':doc_id.hex}}
        )
        return retriever

# di[service_chroma] = service_chroma()

from doc2json.service.service_document import DocumentService
from doc2json.service.service_chroma import service_chroma

from doc2json.core.config import settings
from doc2json.service.service_unstructured import service_unstructured
import tempfile
from pathlib import Path
import os, uuid, json, tempfile as tf
import logging
from lxml import etree
from uuid import UUID
import asyncio


from unstructured.chunking.basic import chunk_elements
from unstructured.chunking.title import chunk_by_title
from unstructured.staging.base import dict_to_elements, elements_to_json, elements_from_json
from unstructured.documents.elements import Element, ElementMetadata, NarrativeText, Title

from io import StringIO


import chromadb
from chromadb.api import ClientAPI, QueryResult
from chromadb.config import DEFAULT_TENANT, DEFAULT_DATABASE, Settings
from chromadb.api.models.Collection import Collection

from langchain_core.documents import Document
from langchain_chroma.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings


from typing import (
    TYPE_CHECKING,
    Any,
    Callable,
    Dict,
    Iterable,
    List,
    Optional,
    Tuple,
    Type,
)



from langchain_openai import OpenAIEmbeddings
from fastapi import Depends

from doc2json.api.dependencies.base_repositories import get_repository
from doc2json.schemas.schema_documents import DocumentRead
from kink import inject, di

@inject()
class emdedor:
    logger = logging.getLogger(__name__)
    
    @inject
    def __init__(self, doc_service: DocumentService, chroma_service: service_chroma):
        self.doc_service = doc_service
        self.chroma_service = chroma_service

    def get_elemnents_from_json(self, filepath: str) -> list[Element]:
        with open(filepath) as f:
            isd = json.load(f)
            elements = dict_to_elements(isd)
        return elements
    
    def get_text_from_doc(self, doc: DocumentRead) -> str:
        jsonFilePath = self.doc_service.retrieve_text_content_as_json(doc)
        elements: list[Element] = self.get_elemnents_from_json(jsonFilePath)
        text = ''
        for e in elements:
            text += e.text
        return text
        
    def get_test(self, doc_id: str) -> DocumentRead:
        doc_uuid:UUID = UUID(doc_id)
        return asyncio.run(self.doc_service.get_document(doc_uuid));

    def get_test_att(self, lob_oid: int) -> str:
        return asyncio.run(self.doc_service.get_attachment_content(lod_oid=lob_oid));

    def retrieve_doc_file(self, doc_id: UUID) -> str:
        return asyncio.run(self.doc_service.retrieve_doc_file(doc_id=doc_id));

    def get_as_chunk(self, elements: list[Element]) -> list[Element]:
        if (len(elements) == 1):
            if (isinstance(elements[0], list)):
                elements = elements[0]
        tables = [el for el in elements if el.category == "Table"]
        logging.info(f"Found {len(tables)} tables")
        for tab in tables:
            table_html = tab.metadata.text_as_html
            logging.info(table_html)
            parser = etree.XMLParser(remove_blank_text=True)
            file_obj = StringIO(table_html)
            tree = etree.parse(file_obj, parser)
            table_txt = etree.tostring(tree, pretty_print=True).decode()
            logging.info(f"table converted to text:{table_txt}")
            tab.text = table_txt
        elements = chunk_by_title(elements,overlap_all=True)
        return elements

    def elements_to_docs(self, elements: list[Element], source_doc: DocumentRead) -> List[Document]:
        documents = []
        for element in elements:
            e_metadata: ElementMetadata = element.metadata
            metadata = self.__element_metadat_to_dict(metadata=e_metadata)
            metadata["source"] = source_doc.name
            metadata["source_doc_id"] = source_doc.id.hex
            metadata["source_doc_file_name"] = source_doc.name
            documents.append(Document(page_content=element.text, metadata=metadata))
        return documents
    def __element_metadat_to_dict(self, metadata: ElementMetadata) -> dict:
        metadata_dict = metadata.to_dict()
        replace_list = []
        extend_to_dict = {}
        for m in metadata_dict:
            if isinstance(metadata_dict[m], List):
                replace_list.append(m)
                extend_to_dict.update(self.__list_to_dict(m, metadata_dict[m]))
        for m in replace_list:
            metadata_dict.pop(m)
        for m in extend_to_dict:
            metadata_dict[m] = extend_to_dict[m]
        return metadata_dict
    def __list_to_dict(self, item_name:str, item_values: List) -> dict:
        return {f"{item_name}_" + str(i): item_values[i] for i in range(len(item_values))}
    

    # extract json as file from db
    def _extract_json_as_file(self, job_id: str, doc_id: str) -> Path:
        newFile = tempfile.NamedTemporaryFile(prefix=job_id)
        extractResult = self.doc_service.retrieve_doc_attachment(doc_id=doc_id, newFileName=newFile.name)
        return Path(extractResult);
    
    async def embed(self, job_id: str, doc_id: UUID) -> List[str]:
        result = await self.__embed(job_id=job_id, doc_id=doc_id)
        json_data = json.dumps(result)
        result_json = json.loads(json_data)
        return json.dumps(result_json, ensure_ascii=False, indent=None)
    
    async def __embed(self, job_id: str, doc_id: UUID) -> List[str]:
        doc: DocumentRead = await self.doc_service.get_document(document_id=doc_id)
        jsonFilePath = self.doc_service.retrieve_text_content_as_json(doc)
        elements: list[Element] = self.get_elemnents_from_json(jsonFilePath)
        documents: List[Document] = self.elements_to_docs(self.get_as_chunk(elements), source_doc=doc)
        return self.chroma_service.add_documents_vector_store(documents=documents)

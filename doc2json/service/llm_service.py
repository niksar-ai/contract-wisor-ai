from doc2json.service.service_document import DocumentService
from doc2json.core.config import settings
from doc2json.service.service_unstructured import service_unstructured
import tempfile
from pathlib import Path
import os, uuid, json, tempfile as tf
import logging
from lxml import etree
from uuid import UUID
import asyncio

from langchain_core.documents import Document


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
from langchain_core.vectorstores import VectorStoreRetriever
from langchain_chroma.vectorstores import Chroma, Embeddings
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
from kink import inject

@inject()
class service_llm:
    logger = logging.getLogger(__name__)
    
    @inject
    def __init__(self, doc_service: DocumentService):
        self.doc_service = doc_service
    
    def get_embeddings(self) -> Embeddings:
        return self.get_embeddings_openai()
    
    def get_embeddings_ollama(self) -> Embeddings:
        ollama_base_url = "http://host.docker.internal:7869"
        ollama_model = "mxbai-embed-large" #"nomic-embed-text" #"llama3-gradient"
        embeddings_model = "llama3-gradient"
        embeddings = OllamaEmbeddings(
            base_url=ollama_base_url, model=embeddings_model,
            num_ctx=156000
        )
        return embeddings
    
    def get_embeddings_openai(self):
        return OpenAIEmbeddings(model="text-embedding-3-large")
    


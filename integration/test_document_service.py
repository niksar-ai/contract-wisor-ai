import time, datetime
import unittest
from uuid import uuid4, UUID
from langchain_core.documents import Document
from doc2json.service.embeddor import emdeddor
from doc2json.service.service_document import DocumentService
import logging

logger = logging.getLogger(__name__)
import warnings

import asyncio
import pytest_asyncio
import pytest

class TestDocumentService(unittest.TestCase):

    def test_retrieve_content_as_file_by_id(self):
        doc_service = DocumentService()
        job_id = f'{uuid4()}'
        doc_id = UUID('{2a59e443-cc34-442b-b54b-a2f05f0c6fdd}')
        logger.info(f"job_id {job_id}, doc_id {doc_id}")
        retVal = asyncio.run(doc_service.retrieve_content_as_file_by_id(doc_id=doc_id))
        logger.info(f"retVal {retVal}")
    
    
    def test_retrieve_text_content_as_json_by_id(self):
        doc_service = DocumentService()
        job_id = f'{uuid4()}'
        doc_id = UUID('{2a59e443-cc34-442b-b54b-a2f05f0c6fdd}')
        logger.info(f"job_id {job_id}, doc_id {doc_id}")
        retVal = asyncio.run(doc_service.retrieve_text_content_as_json_by_id(doc_id=doc_id))
        logger.info(f"retVal {retVal}")

if __name__ == "__main__":
    unittest.main()

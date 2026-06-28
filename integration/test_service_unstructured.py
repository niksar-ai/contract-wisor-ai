import time, datetime
import unittest
from uuid import uuid4, UUID
from kink import di
from langchain_core.documents import Document
from doc2json.service.service_unstructured import service_unstructured
from doc2json.service.embeddor import emdeddor
from doc2json.service.extractor import extractor
from doc2json.service.service_document import DocumentService
from doc2json.service.wisor import service_wisor
import logging

logger = logging.getLogger(__name__)
import warnings

import asyncio
import pytest_asyncio
import pytest
from unstructured.nlp.tokenize import download_nltk_packages
class TestServiceUnstructured(unittest.TestCase):

    def test_to_json(self):
        # extractor_service :extractor = extractor()
        # doc_service: DocumentService = DocumentService()
        
        service: service_unstructured = di[service_unstructured]
        job_id = f'{uuid4()}'
        doc_id = UUID('{2a59e443-cc34-442b-b54b-a2f05f0c6fdd}')
        logger.info(f"job_id {job_id}, doc_id {doc_id}")
        retVal = service.toJson("/home/msunkur/dev/cs-projects/contractwisorai/contract-workflow/python/contract-wisor-python/2a59e443cc34442bb54ba2f05f0c6fdd-Roofing-Contract-Agreement.docx", content_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document")
        
        
        # retVal = asyncio.run(service.to(job_id=job_id, doc_id=doc_id))
        logger.info(f"retVal {retVal}")
        
    # def test_download_nltk_packages(self):
    #     logger.info("retVal")
    #     download_nltk_packages()

if __name__ == "__main__":
    unittest.main()

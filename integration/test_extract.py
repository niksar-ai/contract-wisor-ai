import time, datetime
import unittest
from uuid import uuid4, UUID
from langchain_core.documents import Document
from doc2json.service.embeddor import emdeddor
from doc2json.service.extractor import extractor
import logging

logger = logging.getLogger(__name__)
import warnings

import asyncio
import pytest_asyncio
import pytest
class TestExtract(unittest.TestCase):

    def test_extract(self):
        extract_service = extractor()
        
        job_id = f'{uuid4()}'
        doc_id = UUID('{2a59e443-cc34-442b-b54b-a2f05f0c6fdd}')
        logger.info(f"job_id {job_id}, doc_id {doc_id}")

        retVal = asyncio.run(extract_service.extract(job_id=job_id, doc_id=doc_id))
        logger.info(f"retVal {retVal}")

if __name__ == "__main__":
    unittest.main()

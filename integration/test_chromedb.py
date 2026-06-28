import time, datetime
import unittest
from uuid import uuid4, UUID
from langchain_core.documents import Document
from doc2json.service.embeddor import emdeddor
from doc2json.service.extractor import extractor
import logging

from doc2json.service.service_chroma import service_chroma

logger = logging.getLogger(__name__)
import warnings

import asyncio
import pytest_asyncio
import pytest
class TestChroma(unittest.TestCase):

    def test_get_document_from_chroma_collection_as_query_result_filtered_by_source_doc_id(self):
        chroma = service_chroma()
        doc_id = UUID('2a59e443-cc34-442b-b54b-a2f05f0c6fdd')
        retVal = chroma.get_document_from_chroma_collection_as_query_result_filtered_by_source_doc_id(doc_id)
        logger.info(f"retVal {retVal}")
    

    def test_chromedb_client(self):
        chroma = service_chroma()
        ret = chroma.get_document_as_retriever(self._get_sample_document())
        retVal = ret.invoke(" sozlesme tarihi")
        logger.info(f"retVal {retVal}")
        retVal = ret.invoke(" sozlesme taraflari")
        logger.info(f"retVal {retVal}")

    def _get_sample_document(self):
        doc_id = UUID('2a59e443-cc34-442b-b54b-a2f05f0c6fdd')
        return doc_id

    def test_embed(self):
        embeddor_obj = emdeddor()
        job_id = f'{uuid4()}'
        doc_id = UUID('2a59e443-cc34-442b-b54b-a2f05f0c6fdd')
        logger.info(f"job_id {job_id}, doc_id {doc_id}")
        retVal = asyncio.run(embeddor_obj.embed(job_id=job_id, doc_id=doc_id))
        # retVal = embeddor_obj.embed(job_id=job_id, doc_id=doc_id)
        logger.info(f"retVal {retVal}")

    def test_get(self):
        embeddor_obj = emdeddor()
        job_id = f'{uuid4()}'
        doc_id = '{2a59e443-cc34-442b-b54b-a2f05f0c6fdd}'
        logger.info(f"job_id {job_id}, doc_id {doc_id}")
        coro = embeddor_obj.get_test(doc_id=doc_id)
        retVal = coro #asyncio.run(coro)
        logger.info(f"retVal {retVal}")
    def test_get_att(self):
        embeddor_obj = emdeddor()
        job_id = f'{uuid4()}'
        doc_id = '{2a59e443-cc34-442b-b54b-a2f05f0c6fdd}'
        logger.info(f"job_id {job_id}, doc_id {doc_id}")
        coro = embeddor_obj.get_test_att(lob_oid=18560)
        retVal = coro #asyncio.run(coro)
        logger.info(f"retVal {retVal}")

    def test_retrieve_doc_file(self):
        embeddor_obj = emdeddor()
        job_id = f'{uuid4()}'
        doc_id = UUID('{2a59e443-cc34-442b-b54b-a2f05f0c6fdd}')
        logger.info(f"job_id {job_id}, doc_id {doc_id.hex}")
        coro = embeddor_obj.retrieve_doc_file(doc_id=doc_id)
        retVal = coro #asyncio.run(coro)
        logger.info(f"retVal {retVal}")

    def test_extract(self):
        embeddor_obj = emdeddor()
        job_id = f'{uuid4()}'
        doc_id = '{2a59e443-cc34-442b-b54b-a2f05f0c6fdd}'
        logger.info(f"job_id {job_id}, doc_id {doc_id}")
        retVal = embeddor_obj._extract_json_as_file(job_id=job_id, doc_id=doc_id);
        logger.info(f"retVal {retVal}")
    
    def test_ocr(self):
        ext = extractor()
        job_id = f'{uuid4()}'
        doc_id = '2a59e443-cc34-442b-b54b-a2f05f0c6fdd'
        logger.info(f"job_id {job_id}, doc_id {doc_id}")
        retVal = ext.extract(job_id=job_id, doc_id=doc_id);
        logger.info(f"retVal {retVal}")
                              
    def test_print_time_diff(self):
        start = time.time()
        time.sleep(1)
        end = time.time()
        diff = end - start
        logger.info(f"Time elapsed: {diff} seconds")
        self.assertTrue(diff >= 1)

        str_time = datetime.datetime.now().isoformat(sep="-", timespec="seconds")
        filename = "./test9" + str_time + ".xlsx"
        logger.info(filename)


if __name__ == "__main__":
    unittest.main()


import unittest
from unittest.mock import patch

from doc2json.service.llm.contract_query_model import ContractQuery, ContractQueryModel, QueriesLoader

import logging
logger = logging.getLogger(__name__)

class TestQueriesLoader(unittest.TestCase):

    def test_load_queries_from_json_file(self):
        queries = QueriesLoader.load_queries_from_json_file()
        logger.info(f"queries {queries}")
        
    def test_ContractQueryModel(self):
        contract_query = ContractQueryModel(document_name="contract_query_model", queries=QueriesLoader.load_queries_from_json_file())
        logger.info(f"contract_query {contract_query}")

if __name__ == "__main__":
    unittest.main()
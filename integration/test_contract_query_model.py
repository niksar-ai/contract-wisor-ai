import json
import unittest
from uuid import uuid4, UUID
from langchain_core.documents import Document
from doc2json.service.embeddor import emdeddor
from doc2json.service.extractor import extractor
import logging
from doc2json.service.llm.contract_query_model import MainModel, ContractQueryModel
import unittest
from unittest.mock import patch
from doc2json.service.llm.contract_query_model import QueriesLoader, ContractQuery

logger = logging.getLogger(__name__)

class TestContractQueryModel(unittest.TestCase):

    def test_main_model(self):
        main_model_schema = MainModel.model_json_schema()  # (1)!
        print(json.dumps(main_model_schema, indent=2))  # (2)!

    def test_contract_query_model(self):
        contract_query_model_schema = ContractQueryModel.model_json_schema()  # (1)!
        logger.info((json.dumps(contract_query_model_schema, indent=2)) ) # (2)!

if __name__ == "__main__":
    unittest.main()

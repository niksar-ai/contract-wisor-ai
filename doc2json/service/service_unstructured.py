import logging
import os
import json
from kink import inject
from unstructured.staging.base import elements_to_json

#from unstructured.partition.pptx import partition_pptx
#from unstructured.partition.html import partition_html
#from unstructured.partition.epub import partition_epub
#from unstructured.partition.pdf import partition_pdf
from unstructured.partition.auto import partition
#from unstructured.partition.md import partition_md
#from unstructured_client.models.errors import SDKError
#from unstructured.chunking.basic import chunk_elements
#from unstructured.chunking.title import chunk_by_title
#from unstructured.staging.base import dict_to_elements
from io import StringIO
from lxml import etree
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
# import chromadb

# from langchain_core.documents import Document
# from langchain_openai import OpenAIEmbeddings
# from langchain_community.vectorstores import Chroma
# from langchain.prompts.prompt import PromptTemplate
# from langchain_openai import OpenAI
# from langchain.chains import ConversationalRetrievalChain, LLMChain
# from langchain.chains.qa_with_sources import load_qa_with_sources_chain
# from langchain_community.embeddings import OllamaEmbeddings
# from transformers import AutoModel
# from numpy.linalg import norm

from unstructured import file_utils

from dotenv import load_dotenv, dotenv_values

from pathlib import Path
from unstructured_ingest.interfaces import (
    BaseDestinationConnector,
    BaseSourceConnector,
    ChunkingConfig,
    EmbeddingConfig,
    PartitionConfig,
    ProcessorConfig,
    ReadConfig,
    PermissionsConfig,
    ProcessorConfig,
    RetryStrategyConfig,
)

# from unstructured.ingest.v2.logger import logger
# from unstructured.ingest.v2.pipeline.pipeline import Pipeline
# from unstructured.ingest.v2.processes.chunker import ChunkerConfig
# from unstructured.ingest.v2.processes.connectors.fsspec.fsspec import (
#     FileConfig,
#     FsspecConnectionConfig,
#     FsspecIndexer,
# )
# from unstructured.ingest.v2.processes.connectors.local import LocalIndexer, LocalIndexerConfig, LocalDownloaderConfig, LocalDownloader, LocalUploaderConfig

from unstructured_ingest.connector.local import LocalSourceConnector, SimpleLocalConfig
from unstructured_ingest.processor import process_documents

# from unstructured.ingest.v2.processes.embedder import EmbedderConfig
# from unstructured.ingest.v2.processes.partitioner import PartitionerConfig

# from unstructured.ingest.v2.processes.connector_registry import (
#     ConnectionConfigT,
#     DownloaderConfigT,
#     IndexerConfigT,
#     UploaderConfigT,
#     UploadStagerConfigT,
#     destination_registry,
#     source_registry,
# )

# from langchain_community.vectorstores.utils import filter_complex_metadata

@inject()
class service_unstructured:
    logger = logging.getLogger(__name__)

    lesson = "6"

    base_path = Path(__file__).parent.parent / ".conda" / "tmp"
    docs_path = Path(__file__).parent.parent / "example-docs" / "selcuk"
    work_dir = base_path / "tmp_ingest"
    output_path = work_dir / "output"
    download_path = work_dir / "download"

    def setUp(self):
        load_dotenv("~/.env")
        self.output_path.mkdir(parents=True, exist_ok=True)
        self.work_dir.mkdir(parents=True, exist_ok=True)
        self.download_path.mkdir(parents=True, exist_ok=True)

    def lesson_number(self) -> str:
        return self.lesson

    def toJson(self, path: str, content_type: str) -> str:
        doc_path: Path = Path(path)
        process_configs = ProcessorConfig(
            reprocess=False,          # Ignore cached content and reprocess if True
            verbose=True,             # Enable debug logging
            # Path for saving intermediate results

            work_dir=self.work_dir.resolve().as_posix(),
            output_dir=self.output_path.resolve().as_posix(),       # Path for final results
            num_processes=4,          # Number of workers to use in the pool
            raise_on_error=True      # Raise an error if any document fails

        )
        read_configs: ReadConfig = ReadConfig()

        local_connector = LocalSourceConnector(
            connector_config=SimpleLocalConfig(
                input_path=doc_path.as_posix()
                # recursive=True,
            ),
            read_config=read_configs,
            processor_config=process_configs,
        )
        additional_partition_args = {"extract_images_in_pdf": True, "extract_image_block_types": [
            "Image", "Table"], "extract_image_block_to_payload": False, "extract_image_block_output_dir": self.output_path.resolve().as_posix(), "metadata_page_number": True, "include_page_breaks":False}
        # partition_config = partition(
            
        #     strategy="hi_res",
        #                              ocr_languages=[
        #                                        "eng", "tur"],
        #                                    hi_res_model_name="yolox",
        #                                    metadata_include=["metadata_page_number","page_number"],
        #                                    skip_infer_table_types=[],
        #                                    pdf_infer_table_structure=True,
        #                                    include_page_breaks = False,
        #                                    additional_partition_args=additional_partition_args
        #                              )
        # partition_config = PartitionConfig(strategy="hi_res",
        #                                    ocr_languages=[
        #                                        "eng", "tur"],
        #                                    hi_res_model_name="yolox",
        #                                    metadata_include=["metadata_page_number","page_number"],
        #                                    skip_infer_table_types=[],
        #                                    pdf_infer_table_structure=True,
        #                                    additional_partition_args=additional_partition_args
                                        #    )
                                        
        elements = partition(filename=path, content_type=content_type, strategy="hi_res",ocr_languages=[
                                               "eng", "tur"],hi_res_model_name="yolox",skip_infer_table_types=[],
                                           pdf_infer_table_structure=True,
                                           
                                           **additional_partition_args )
        json_path: Path = Path(path + ".json")
        elements_to_json(elements=elements, filename=json_path)
        self.logger.info(json_path.as_posix)
        return json_path.as_posix()
    
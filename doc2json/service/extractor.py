
from doc2json.schemas.schema_documents import DocumentRead
from doc2json.service.service_unstructured import service_unstructured
import tempfile
from pathlib import Path
from uuid import UUID

import logging, json

from doc2json.service.service_document import DocumentService
from kink import inject, di

@inject()
class extractor:
    logger = logging.getLogger(__name__)

    @inject
    def __init__(self, doc_service: DocumentService):
        self.doc_service = doc_service
        self.logger = logging.getLogger(__name__)

    async def extract(self, job_id: str, doc_id: UUID) -> str:
        result = await self.__extract(job_id=job_id, doc_id=doc_id)
        return json.dumps({"path": result}, ensure_ascii=False, indent=None)
        
    async def __extract(self, job_id: str, doc_id: UUID) -> str:
        newFile = tempfile.NamedTemporaryFile(prefix=job_id)
        doc: DocumentRead = await self.doc_service.get_document(document_id=doc_id)
        mime = doc.document_file_type #mimetypes.MimeTypes().guess_type(fileContent)
        filePath = await self.doc_service.retrieve_content_as_file_by_id(doc_id=doc_id)
        jsonPathStr: str = service_unstructured().toJson(path=filePath,  content_type=mime);
        self.logger.info(f"jsonPath:{jsonPathStr}")
        await self.doc_service.store_file_json(doc_id=doc_id, file_path=jsonPathStr)
        jsonPath = Path(jsonPathStr)
        if(jsonPath.exists()):
            jsonPath.unlink()
        return jsonPath.__str__()




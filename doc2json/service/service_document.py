from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Body, Depends, HTTPException, Query, status

from doc2json.api.dependencies.base_repositories import get_repository
from doc2json.db.errors import EntityDoesNotExist
from doc2json.db.repositories.repo_documents import DocumentRepository
from doc2json.schemas.schema_documents import DocumentCreate, DocumentPatch, DocumentRead
import tempfile

import psycopg2
from doc2json.core.config import settings
import logging, mimetypes
from kink import inject, di

@inject()
class DocumentService:
  logger = logging.getLogger(__name__)

  @inject
  def __init__(self, repository: DocumentRepository):
    self.repository = repository

  async def create_document(
      document_create: DocumentCreate = Body(...),
      repository: DocumentRepository = Depends(get_repository(DocumentRepository)),
  ) -> DocumentRead:
      return await repository.create(document_create=document_create)
  
  async def get_documents(
      limit: int = Query(default=10, lte=100),
      offset: int = Query(default=0),
      repository: DocumentRepository = Depends(get_repository(DocumentRepository)),
  ) -> list[Optional[DocumentRead]]:
      return await repository.list(limit=limit, offset=offset)


  async def get_document(self,
      document_id: UUID
  ) -> DocumentRead:
      try:
          await self.repository.get(document_id=document_id)
      except EntityDoesNotExist:
          raise HTTPException(
              status_code=status.HTTP_404_NOT_FOUND, detail="Document not found!"
          )

      return await self.repository.get(document_id=document_id)
  
  async def get_attachment_content(self, lod_oid: int) -> str:
      try:
          return await self.repository.get_attachment(lob_oid=lod_oid)
      except EntityDoesNotExist:
          raise HTTPException(
              status_code=status.HTTP_404_NOT_FOUND, detail="Document not found!"
          )
      

  async def delete_document(
      document_id: UUID,
      repository: DocumentRepository = Depends(get_repository(DocumentRepository)),
  ) -> None:
      try:
          await repository.get(document_id=document_id)
      except EntityDoesNotExist:
          raise HTTPException(
              status_code=status.HTTP_404_NOT_FOUND, detail="Document not found!"
          )

      return await repository.delete(document_id=document_id)


  async def update_document(
      document_id: UUID,
      document_patch: DocumentPatch = Body(...),
      repository: DocumentRepository = Depends(get_repository(DocumentRepository)),
  ) -> DocumentRead:
      try:
          await repository.get(document_id=document_id)
      except EntityDoesNotExist:
          raise HTTPException(
              status_code=status.HTTP_404_NOT_FOUND, detail="Document not found!"
          )

      return await repository.patch(
          document_id=document_id, document_patch=document_patch
      )
  
  def __retrieve_lob_as_file(self, doc_id: UUID, doc_name: str, lob_oid: int, suffix: str = "") -> str:
    #    with tempfile.TemporaryDirectory(prefix="doc2json") as tmpdir:
    prefix = f"{doc_id.hex}-{doc_name}"
    with tempfile.NamedTemporaryFile(prefix=prefix, suffix=suffix, delete=False) as new_file:
        new_file_path = self.repository.retrieve_file(lob_oid=lob_oid, newFilePath=new_file.name)
        return new_file_path

  async def retrieve_content_as_file_by_id(self, doc_id: UUID) -> str:
        doc = await self.repository.get(doc_id)
        return self.__retrieve_lob_as_file(doc_id, doc.name, doc.content)
  
  def retrieve_content_as_file(self, doc: DocumentRead) -> str:
      return self.__retrieve_lob_as_file(doc.id, doc.name, doc.content)
  
  def retrieve_content_as_file_by_doc(self, doc: DocumentRead) -> str:
    return self.retrieve_content_as_file(doc)
  
  def retrieve_text_content_as_json(self, doc: DocumentRead) -> str:
    return self.__retrieve_lob_as_file(doc_id=doc.id, doc_name=doc.name, lob_oid=doc.text_content, suffix=".json")
  
  async def retrieve_text_content_as_json_by_id(self, doc_id: UUID) -> str:
    doc = await self.repository.get(doc_id)
    return self.retrieve_text_content_as_json(doc)
  
  async def store_file_json(self, doc_id: str, file_path):
    return self.repository.store_json(doc_id, file_path)

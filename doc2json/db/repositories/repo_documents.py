from typing import Optional
from uuid import UUID

from sqlmodel import select
import psycopg2
from doc2json.core.config import settings
import logging, mimetypes
from doc2json.db.tables.base_class import StatusEnum
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel.ext.asyncio.session import AsyncSession

from doc2json.db.errors import EntityDoesNotExist
from doc2json.db.tables.table_document import Document
from doc2json.schemas.schema_documents import DocumentCreate, DocumentPatch, DocumentRead
from doc2json.api.dependencies.base_repositories import  AbstractRepository, get_db
from kink import di


class DocumentRepository(AbstractRepository):
    # def __init__(self, session: AsyncSession) -> None:
    #     self.session = session

    async def _get_instance(self, document_id: UUID):
        statement = (
            select(Document)
            .where(Document.id == document_id)
            # .where(Document.status != StatusEnum.deleted)
        )
        # async_session = (self.get_session())
        # with self.connection as connection:
            # ses = next(connection)
        async with self.get_session() as session:
            results = await session.exec(statement)
        return results.first()
    
    # async def session(self) -> AsyncSession:
    #     async with anext(self.session) as get_ses:
    #         yield get_ses
    #         await get_ses.commit()

    # async def ses(self):
    #     ses1 = await anext(self.session_generator)
    #     return ses1

    async def create(self, Document_create: DocumentCreate) -> DocumentRead:
        db_Document = Document.from_orm(Document_create)
        self.session.add(db_Document)
        await self.session.commit()
        await self.session.refresh(db_Document)

        return DocumentRead(**db_Document.dict())

    async def list(self, limit: int = 10, offset: int = 0) -> list[DocumentRead]:
        statement = (
            (select(Document).where(Document.status != StatusEnum.deleted))
            .offset(offset)
            .limit(limit)
        )
        results = await self.session.exec(statement)

        return [DocumentRead(**Document.dict()) for Document in results]

    async def get(self, document_id: UUID) -> Optional[DocumentRead]:
        db_Document = await self._get_instance(document_id)

        if db_Document is None:
            raise EntityDoesNotExist

        return DocumentRead(**db_Document.dict())

    async def patch(
        self, document_id: UUID, Document_patch: DocumentPatch
    ) -> Optional[DocumentRead]:
        db_Document = await self._get_instance(document_id)

        if db_Document is None:
            raise EntityDoesNotExist

        Document_data = Document_patch.dict(exclude_unset=True, exclude={"id"})
        for key, value in Document_data.items():
            setattr(db_Document, key, value)

        self.session.add(db_Document)
        await self.session.commit()
        await self.session.refresh(db_Document)

        return DocumentRead(**db_Document.dict())

    async def delete(self, document_id: UUID) -> None:
        db_Document = await self._get_instance(document_id)

        if db_Document is None:
            raise EntityDoesNotExist

        setattr(db_Document, "status", StatusEnum.deleted)
        self.session.add(db_Document)

        await self.session.commit()

di[DocumentRepository] = DocumentRepository()

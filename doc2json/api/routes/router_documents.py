from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Body, Depends, HTTPException, Query, status

from doc2json.api.dependencies.base_repositories import get_repository
from doc2json.db.errors import EntityDoesNotExist
from doc2json.db.repositories.repo_documents import DocumentRepository
from doc2json.schemas.schema_documents import DocumentCreate, DocumentPatch, DocumentRead

router = APIRouter()


@router.post(
    "/documents",
    response_model=DocumentRead,
    status_code=status.HTTP_201_CREATED,
    name="create_document",
)
async def create_document(
    document_create: DocumentCreate = Body(...),
    repository: DocumentRepository = Depends(get_repository(DocumentRepository)),
) -> DocumentRead:
    return await repository.create(document_create=document_create)


@router.get(
    "/documents",
    response_model=list[Optional[DocumentRead]],
    status_code=status.HTTP_200_OK,
    name="get_documents",
)
async def get_documents(
    limit: int = Query(default=10, lte=100),
    offset: int = Query(default=0),
    repository: DocumentRepository = Depends(get_repository(DocumentRepository)),
) -> list[Optional[DocumentRead]]:
    return await repository.list(limit=limit, offset=offset)


@router.get(
    "/documents/{document_id}",
    response_model=DocumentRead,
    status_code=status.HTTP_200_OK,
    name="get_document",
)
async def get_document(
    document_id: UUID,
    repository: DocumentRepository = Depends(get_repository(DocumentRepository)),
) -> DocumentRead:
    try:
        await repository.get(document_id=document_id)
    except EntityDoesNotExist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Document not found!"
        )

    return await repository.get(document_id=document_id)


@router.delete(
    "/documents/{document_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    name="delete_document",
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


@router.put(
    "/documents/{document_id}",
    response_model=DocumentRead,
    status_code=status.HTTP_200_OK,
    name="delete_document",
)
async def delete_document(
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

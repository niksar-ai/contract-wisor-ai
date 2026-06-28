from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Body, Depends, HTTPException, Query, status

from doc2json.api.dependencies.base_repositories import get_repository
from doc2json.db.errors import EntityDoesNotExist
from doc2json.db.repositories.transactions import TransactionRepository
from doc2json.schemas.transactions import TransactionCreate, TransactionPatch, TransactionRead

from doc2json.service.extractor import extractor
router = APIRouter()

# for kubernetes health check
@router.get("/")  
async def root():
    return {"Say": "Hello!"}  

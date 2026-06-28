import json
from uuid import UUID, uuid4

from doc2json.service.embeddor import emdedor
from doc2json.service.extractor import extractor
from doc2json.service.wisor import service_wisor
from fastapi import APIRouter, status

from kink import di
router = APIRouter()

@router.get("/")
async def root():  
    return {"Say": "Hello!"}  

@router.get("/parse/{id}",
            status_code=status.HTTP_200_OK,name="parse") 
async def parse(id: str):
    doc_id = UUID(id)
    job_id = job_id = f'{uuid4()}'
    extractorS = di[extractor]
    result:str = await extractorS.extract(job_id=job_id, doc_id=doc_id)
    return result

@router.get("/embed/{id}",
            status_code=status.HTTP_200_OK,name="embed") 
async def embed(id: str):
    doc_id = UUID(id)
    job_id = job_id = f'{uuid4()}'
    emdedorS: emdedor = di[emdedor]
    result = await emdedorS.embed(job_id=job_id, doc_id=doc_id)
    return result

@router.get("/analyze/{id}",
            status_code=status.HTTP_200_OK,name="analyze") 
async def analyze(id: str):
    doc_id = UUID(id)
    jub_id = job_id = f'{uuid4()}'
    wisorS = di[service_wisor]
    result = await wisorS.analyze(job_id=job_id, doc_id=doc_id)
    return result

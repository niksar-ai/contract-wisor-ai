
import asyncio
import uvicorn
from fastapi import FastAPI, status
from threading import Thread

from doc2json.core.config import settings  
from doc2json.api.router import router  
from doc2json.db.sessions import create_tables
from doc2json.workflow.worker import TemporalWorker

import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(  
    title=settings.title,  
    version=settings.version,  
    description=settings.description,  
    openapi_prefix=settings.openapi_prefix,  
    docs_url=settings.docs_url,  
    openapi_url=settings.openapi_url,
)
  
app.include_router(router, prefix=settings.api_prefix)  
  
  
@app.get("/")  
async def root():  
    return {"Say": "Hello!"}  
  
  
@app.get(  
    "/init_tables",  
    status_code=status.HTTP_200_OK,  
    name="init_tables"  
)  
async def init_tables():  
    create_tables()

def worker_main():
    asyncio.run(TemporalWorker.temporal_main())

def uvicorn_run():
    uvicorn.run(app, host="0.0.0.0", port=8000)

def run():
    thread1 = Thread(target = worker_main)
    thread1.start()
    thread2 = Thread(target = uvicorn_run)
    thread2.start()
    thread1.join()
    thread2.join()    

logger.info(f"__name__=" + __name__)

if __name__ == "__main__":
    logger.info(f"starting main...")
    run()
    logger.info(f"ending main...")



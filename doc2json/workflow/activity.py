from uuid import UUID, uuid4
from temporalio import activity
import logging, json
from doc2json.service import wisor
from doc2json.service.extractor import extractor
from doc2json.service.embeddor import emdedor
from doc2json.service.wisor import service_wisor
from kink import di

logger = logging.getLogger(__name__)

# Basic activity that logs and does string concatenation
@activity.defn
async def parseDocument(inputJsonStr: str) -> str:
    input = json.loads(inputJsonStr)
    job_id = input['jobId']
    docId = input['docId']
    doc_id = UUID("{" + docId + "}")
    log_info = f"Running activity parseDocument with parameter {inputJsonStr}"
    activity.logger.info(log_info)
    logger.info(log_info)
    extractor_service : extractor = di[extractor]
    result = await extractor_service.extract(job_id, doc_id)
    log_info =  f"parseDocument finished :  :{inputJsonStr}! : {result}"
    logger.info(log_info)
    return result
@activity.defn
async def embedDocument(inputJsonStr: str) -> str:
    input = json.loads(inputJsonStr)
    job_id = input['jobId']
    docId = input['docId']
    doc_id = UUID("{" + docId + "}")
    log_info = f"Running activity embedDocument with parameter {inputJsonStr}"
    activity.logger.info(log_info)
    logger.info(log_info)
    emdedor_service : emdedor = di[emdedor]
    result = await emdedor_service.embed(job_id, doc_id)
    log_info =  f"embedDocument finished :  :{inputJsonStr}! : {result}"
    logger.info(log_info)
    return result

@activity.defn
async def analyzeDocument(inputJsonStr: str) -> str:
    input = json.loads(inputJsonStr)
    job_id = input['jobId']
    docId = input['docId']
    doc_id = UUID("{" + docId + "}")
    log_info = f"Running activity analyzeDocument with parameter {inputJsonStr}"
    activity.logger.info(log_info)
    logger.info(log_info)
    wisor_service : service_wisor = di[service_wisor]
    result = await wisor_service.analyze(doc_id)
    log_info =  f"analyzeDocument finished :  :{inputJsonStr}! : {result}"
    logger.info(log_info)
    return result

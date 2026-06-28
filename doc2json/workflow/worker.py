
from doc2json.core import config
from temporalio.client import Client
from temporalio.worker import Worker
import time, os, logging
from doc2json.workflow.activity import parseDocument, embedDocument,analyzeDocument

logger = logging.getLogger(__name__)

class TemporalWorker:

    @staticmethod
    async def temporal_main():
        logger.info(f"sleeping for 15 seconds")
        x = range(1)
        for n in x:
            time.sleep(1)
            logger.info(n)

        temporalURL = config.settings.temporal_address
        logger.info(f"envron temporalURL:{temporalURL}")
        client = await Client.connect(temporalURL)
        worker = Worker(
            client,
            task_queue="contract-wisor-taskqueue",
            # task_queue="extract-document-taskqueue",
            activities=[parseDocument, embedDocument,analyzeDocument],
        )
        await worker.run()

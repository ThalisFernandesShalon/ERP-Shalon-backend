import time
import schedule
from core.logger import LoggerInfos, configure_logging
from modules.trello import service as trello_service

configure_logging()
logger = LoggerInfos("scheduler")


def job():
    logger.info("Running scheduled Trello sync...")
    try:
        success = trello_service.sync_trello_data()
        if success:
            logger.info("Scheduled sync completed successfully")
        else:
            logger.error("Scheduled sync failed")
    except Exception as e:
        logger.error(f"Error in scheduled sync: {e}")


schedule.every(60).minutes.do(job)

logger.info("Scheduler started. Waiting for scheduled jobs...")

if __name__ == "__main__":
    # Run first sync immediately
    job()
    while True:
        schedule.run_pending()
        time.sleep(1)

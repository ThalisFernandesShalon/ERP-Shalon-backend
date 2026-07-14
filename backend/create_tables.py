from core.db import Base, engine
from core.models.trello import TrelloBoard, TrelloList, TrelloCard
from core.logger import configure_logging, LoggerInfos

configure_logging()
logger = LoggerInfos("create_tables")


def create_tables():
    logger.info("Creating database tables...")
    try:
        Base.metadata.create_all(bind=engine)
        logger.info("Tables created successfully!")
    except Exception as e:
        logger.error(f"Error creating tables: {e}")
        raise


if __name__ == "__main__":
    create_tables()

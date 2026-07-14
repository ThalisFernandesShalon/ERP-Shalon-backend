import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Banco
    DATABASE_URL = os.getenv("DATABASE_URL")

    # Redis
    REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")

    # Auth
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
    JWT_EXPIRATION_MINUTES = int(os.getenv("JWT_EXPIRATION_MINUTES", 60))

    # App
    DEBUG = os.getenv("DEBUG", "false").lower() == "true"
    ENV = os.getenv("ENV", "production")

    # Trello
    TRELLO_API_KEY = os.getenv("TRELLO_API_KEY")
    TRELLO_TOKEN = os.getenv("TRELLO_TOKEN")
    TRELLO_BOARD_ID = os.getenv("TRELLO_BOARD_ID")

    # Excel
    EXCEL_FILE_PATH = os.getenv("EXCEL_FILE_PATH", "trello_cards.xlsx")

    @staticmethod
    def validate():
        required = ["JWT_SECRET_KEY"]
        missing = [k for k in required if not os.getenv(k)]
        if missing:
            raise EnvironmentError(f"Variáveis obrigatórias ausentes: {missing}")
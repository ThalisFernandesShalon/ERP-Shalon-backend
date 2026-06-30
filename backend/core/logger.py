import logging
import logging.handlers
import os

DEFAULT_LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()
DEFAULT_LOG_FILE = os.getenv("LOG_FILE_PATH", "logs/app.log")
DEFAULT_MAX_BYTES = int(os.getenv("LOG_MAX_BYTES", 10 * 1024 * 1024))
DEFAULT_BACKUP_COUNT = int(os.getenv("LOG_BACKUP_COUNT", 5))
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def configure_logging(
    level: str | int | None = None,
    log_file: str | None = None,
    max_bytes: int | None = None,
    backup_count: int | None = None,
    use_console: bool = True,
    use_file: bool = True,
) -> None:
    """Configura o logging do sistema com formato padrão e handlers opcionais."""
    log_level = level or DEFAULT_LOG_LEVEL
    if isinstance(log_level, str):
        log_level = getattr(logging, log_level.upper(), logging.INFO)

    root_logger = logging.getLogger()
    root_logger.setLevel(log_level)
    root_logger.handlers.clear()
    root_logger.propagate = False

    formatter = logging.Formatter(LOG_FORMAT, DATE_FORMAT)

    if use_console:
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        console_handler.setLevel(log_level)
        root_logger.addHandler(console_handler)

    if use_file:
        log_file_path = log_file or DEFAULT_LOG_FILE
        log_dir = os.path.dirname(log_file_path)
        if log_dir and not os.path.isdir(log_dir):
            os.makedirs(log_dir, exist_ok=True)

        file_handler = logging.handlers.RotatingFileHandler(
            filename=log_file_path,
            maxBytes=max_bytes or DEFAULT_MAX_BYTES,
            backupCount=backup_count or DEFAULT_BACKUP_COUNT,
            encoding="utf-8",
        )
        file_handler.setFormatter(formatter)
        file_handler.setLevel(log_level)
        root_logger.addHandler(file_handler)


def get_logger(name: str | None = None, level: str | int | None = None) -> logging.Logger:
    """Retorna um logger configurado pelo nome, utilizando a configuração global."""
    if not logging.getLogger().handlers:
        configure_logging()
    logger = logging.getLogger(name)
    if level is not None:
        if isinstance(level, str):
            level = getattr(logging, level.upper(), logging.INFO)
        logger.setLevel(level)
    return logger


class LoggerInfos:
    """Classe de logger simples e coerente para uso em todo o sistema."""

    def __init__(self, name: str, level: str | int | None = None):
        self.logger = get_logger(name, level)

    def debug(self, message: str, *args, **kwargs) -> None:
        self.logger.debug(message, *args, **kwargs)

    def info(self, message: str, *args, **kwargs) -> None:
        self.logger.info(message, *args, **kwargs)

    def warning(self, message: str, *args, **kwargs) -> None:
        self.logger.warning(message, *args, **kwargs)

    def error(self, message: str, *args, **kwargs) -> None:
        self.logger.error(message, *args, **kwargs)

    def critical(self, message: str, *args, **kwargs) -> None:
        self.logger.critical(message, *args, **kwargs)

    def exception(self, message: str, *args, **kwargs) -> None:
        self.logger.exception(message, *args, **kwargs)

    def write_log(self, message: str, level: str = "info", *args, **kwargs) -> None:
        level_name = level.lower()
        if level_name == "debug":
            self.logger.debug(message, *args, **kwargs)
        elif level_name == "info":
            self.logger.info(message, *args, **kwargs)
        elif level_name in {"warning", "warn"}:
            self.logger.warning(message, *args, **kwargs)
        elif level_name == "error":
            self.logger.error(message, *args, **kwargs)
        elif level_name == "critical":
            self.logger.critical(message, *args, **kwargs)
        elif level_name == "exception":
            self.logger.exception(message, *args, **kwargs)
        else:
            self.logger.info(message, *args, **kwargs)

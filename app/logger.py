import logging
import os.path

from logging.handlers import RotatingFileHandler
from logging.config import dictConfig
from app.config import get_settings, LogConfig


settings = get_settings()
dictConfig(LogConfig().model_dump())
gunicorn_logger = logging.getLogger('gunicorn.error')

logging_dirname = os.path.dirname(settings.app_logging_path)
if not os.path.isdir(logging_dirname):
    os.mkdir(logging_dirname)

handler = RotatingFileHandler(settings.app_logging_path, maxBytes=50000, backupCount=10)
handler.setFormatter(logging.Formatter('%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'))
gunicorn_logger = logging.getLogger('gunicorn.error')
gunicorn_logger.addHandler(handler)
app_logger = logging.getLogger('spread-racer')
app_logger.addHandler(handler)
gunicorn_logger.setLevel(logging.WARNING)
app_logger.setLevel(logging.WARNING)

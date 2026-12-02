import logging

logging.basicConfig(
    filename="Restaurant/log/log_error",
    level=logging.ERROR,
    format="%(asctime)s - %(filename)s - %(levelname)s - %(message)s"
)

def log_error(error):
    logging.error(error)
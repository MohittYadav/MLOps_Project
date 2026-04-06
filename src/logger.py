import logging
import os 
from datetime import datetime

LOGS_DIR = "logs" # Directory name where log files will be stored
os.makedirs(LOGS_DIR , exist_ok=True)

# Define file name stored inside logs_dir
LOG_FILE = os.path.join(LOGS_DIR , f"log_{datetime.now().strftime('%Y-%m-%d')}.log")

logging.basicConfig(
    filename=LOG_FILE,
    format="%(asctime)s - %(levelname)s - %(message)s",
    level = logging.INFO # Set the logging level to INFO, can be changed to DEBUG, WARNING, ERROR, CRITICAL as per need
)

# Function to get logger instance
def get_logger(name): 
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    return logger
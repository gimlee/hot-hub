"""
Shared file operations utilities
"""
import logging
import os
from datetime import datetime

logging.basicConfig(format='%(asctime)s %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)
logger.setLevel(level=logging.INFO)


def current_time():
    """Get current time as formatted string"""
    return datetime.now().astimezone().strftime('%Y-%m-%d %H:%M:%S %z')


def current_date():
    """Get current date as formatted string"""
    return datetime.now().astimezone().strftime('%Y-%m-%d')


def ensure_dir(file: str):
    """Ensure directory exists for the given file path"""
    directory = os.path.abspath(os.path.dirname(file))
    if not os.path.exists(directory):
        os.makedirs(directory)


def write_text(file: str, text: str):
    """Write text to file with UTF-8 encoding"""
    ensure_dir(file)
    with open(file, mode='w', encoding='utf-8') as f:
        f.write(text)

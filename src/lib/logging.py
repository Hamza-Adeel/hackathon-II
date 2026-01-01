'''
Logging utilities for the Todo Console App
'''

import logging
import sys


def setup_logger(name: str, level: int = logging.INFO) -> logging.Logger:
    '''
    Configure and return a logger instance
    '''
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Prevent adding multiple handlers if logger already exists
    if logger.handlers:
        return logger

    # Create console handler
    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(level)

    # Create formatter
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)

    # Add handler to logger
    logger.addHandler(handler)

    return logger


# Global logger instance for the application
app_logger = setup_logger('TodoApp')
# utils.py

import os
import time
import logging
from typing import Callable, Any

def setup_logger(name: str, level: int = logging.INFO) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            fmt="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(level)
    return logger


def retry_with_backoff(
    func: Callable[[], Any],
    max_retries: int = 3,
    base_delay: float = 1.0,
    logger: logging.Logger = None
) -> Any:
    for attempt in range(1, max_retries + 1):
        try:
            return func()
        except Exception as e:
            if logger:
                logger.warning(f"尝试 {attempt} 失败: {e}")
            if attempt < max_retries:
                delay = base_delay * (2 ** (attempt - 1))
                if logger:
                    logger.info(f"等待 {delay:.1f} 秒后重试...")
                time.sleep(delay)
            else:
                if logger:
                    logger.error("所有重试均失败")
                raise


def ensure_dir_exists(path: str):
    os.makedirs(path, exist_ok=True)
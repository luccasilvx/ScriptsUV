import sys
from loguru import logger


def setup_logging(log_level: str = "INFO") -> None:
    logger.remove()
    logger.add(
        sys.stdout,
        level=log_level,
        colorize=True,
        format=(
            "<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | "
            "<level>{level: <7}</level> | "
            "<cyan>traceId={extra[trace_id]}</cyan> | "
            "<level>{message}</level>"
        ),
    )
    logger.configure(extra={"trace_id": "SYSTEM"})
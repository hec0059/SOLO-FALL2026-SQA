import logging
import time
from functools import wraps
from pathlib import Path
from itertools import count

logger = logging.getLogger("slikube.forensics")
logger.addHandler(logging.NullHandler())
logger.propagate = False

call_ids = count(1)


def configure_forensics():
    Path("logs").mkdir(exist_ok=True)

    handler = logging.FileHandler(
        "logs/forensics-results.txt",
        mode="w",
        encoding="utf-8"
    )

    formatter = logging.Formatter(
        "%(asctime)s UTC | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    formatter.converter = time.gmtime
    handler.setFormatter(formatter)

    logger.addHandler(handler)
    logger.setLevel(logging.INFO)


def forensic_event(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        component = function.__module__
        method = function.__name__
        call_id = next(call_ids)
        start = time.perf_counter()

        logger.info(
            "component=%s method=%s call=%s status=START",
            component, method, call_id
        )

        try:
            result = function(*args, **kwargs)

            logger.info(
                "component=%s method=%s call=%s status=SUCCESS "
                "return_type=%s duration_ms=%.3f",
                component, method, call_id,
                type(result).__name__,
                (time.perf_counter() - start) * 1000
            )

            return result

        except Exception as error:
            logger.error(
                "component=%s method=%s call=%s status=FAILURE "
                "exception=%s duration_ms=%.3f",
                component, method, call_id,
                type(error).__name__,
                (time.perf_counter() - start) * 1000
            )
            raise

    return wrapper

"""
Shared network utilities for HTTP requests
"""
import contextlib
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


def create_retry_config(total=3, backoff_factor=1):
    """Create retry configuration for requests"""
    return Retry(
        total=total,
        backoff_factor=backoff_factor,
        status_forcelist=[k for k in range(400, 600)]
    )


@contextlib.contextmanager
def request_session(headers=None, retries=None):
    """
    Create a requests session with retry logic
    
    Args:
        headers: Optional dict of headers to add to session
        retries: Optional Retry configuration
    """
    if retries is None:
        retries = create_retry_config()
    
    s = requests.session()
    try:
        if headers:
            s.headers.update(headers)
        s.mount("http://", HTTPAdapter(max_retries=retries))
        s.mount("https://", HTTPAdapter(max_retries=retries))
        yield s
    finally:
        s.close()

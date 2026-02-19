import requests
from bs4 import BeautifulSoup
from task00 import build_headers, normalize_url

def get_html(
    url: str,
    *,
    timeout: float = 5.0,
    retries: int = 2,
):
    url = normalize_url(url)
    headers = build_headers()

    last_exeption = None

    for attemps in range(retries + 1):
        try:
            response = requests.get(url, headers=headers, timeout=timeout)
            response.raise_for_status()
            return BeautifulSoup(response.text, "html.parser")
        except Exception as e:
            last_exeption = e

    raise last_exeption
import httpx
from typing import Tuple

DEFAULT_TIMEOUT = 10
HEADERS = {"User-Agent": "WVS/0.1 (+https://portfolio.example)"}

async def fetch(url: str) -> Tuple[int, dict, str]:
    async with httpx.AsyncClient(follow_redirects=True, timeout=DEFAULT_TIMEOUT, headers=HEADERS) as client:
        r = await client.get(url)
        return r.status_code, dict(r.headers), r.text

async def fetch_path(base: str, path: str) -> Tuple[int, dict, str]:
    u = base.rstrip('/') + '/' + path.lstrip('/')
    return await fetch(u)

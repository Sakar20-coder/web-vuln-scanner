from ..http_client import fetch_path

async def simple_get(base_url: str, path: str):
    return await fetch_path(base_url, path)

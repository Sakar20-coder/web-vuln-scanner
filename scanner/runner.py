import asyncio
from typing import Dict, Any
from .http_client import fetch
from .checks import headers as headers_check
from .checks import dir_listing, robots, xss, sqli

async def run_all(base_url: str) -> Dict[str, Any]:
    status, hdrs, body = await fetch(base_url)
    results = []
    results += headers_check.run(status, hdrs)
    dl, rb, xs, sq = await asyncio.gather(
        dir_listing.run(base_url), robots.run(base_url), xss.run(base_url), sqli.run(base_url)
    )
    for chunk in (dl, rb, xs, sq):
        results += chunk

    severity_rank = {"High": 3, "Medium": 2, "Low": 1}
    results.sort(key=lambda r: severity_rank.get(r.get("severity","Low"), 0), reverse=True)

    summary = {
        "target": base_url,
        "status": status,
        "header_count": len(hdrs),
        "total_findings": len(results),
        "by_severity": {
            "High": sum(1 for r in results if r["severity"]=="High"),
            "Medium": sum(1 for r in results if r["severity"]=="Medium"),
            "Low": sum(1 for r in results if r["severity"]=="Low"),
        },
    }
    return {"summary": summary, "findings": results}

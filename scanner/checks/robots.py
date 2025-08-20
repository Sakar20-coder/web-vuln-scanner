from .utils import simple_get

async def run(base_url: str):
    findings = []
    try:
        status, headers, body = await simple_get(base_url, "/robots.txt")
    except Exception:
        return findings
    if status == 200 and "Disallow:" in (body or ""):
        juicy = [line.split(":",1)[1].strip() for line in (body or "").splitlines() if line.startswith("Disallow:")]
        if juicy:
            findings.append({
                "id": "ROBOTS_EXPOSE",
                "severity": "Low",
                "message": "robots.txt reveals potentially sensitive paths.",
                "evidence": juicy[:10],
                "remediation": "Avoid listing sensitive admin/backup paths; rely on auth, not obscurity."
            })
    return findings

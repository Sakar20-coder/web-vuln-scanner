from .utils import simple_get

COMMON = ["/", "/assets/", "/static/", "/images/", "/uploads/", "/backup/", "/.git/", "/.env"]

async def run(base_url: str):
    findings = []
    for p in COMMON:
        status, headers, body = await simple_get(base_url, p)
        if status == 200 and (("Index of" in (body or "")) or ("Directory listing" in (body or "")) or ("Parent Directory" in (body or ""))):
            findings.append({
                "id": "DIR_LISTING",
                "severity": "Medium",
                "path": p,
                "message": f"Directory listing exposed at {p}.",
                "remediation": "Disable autoindex in server config; restrict with auth; remove directly browsable dirs."
            })
        if p in ("/.git/", "/.env") and status < 400:
            findings.append({
                "id": "SENSITIVE_PATH",
                "severity": "High",
                "path": p,
                "message": f"Sensitive path accessible: {p}.",
                "remediation": "Block via server rules; never expose VCS/secret files."
            })
    return findings

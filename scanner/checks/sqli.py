import urllib.parse as up
from ..http_client import fetch

INJ = "' OR '1'='1"

async def run(base_url: str):
    sep = '&' if '?' in base_url else '?'
    url = f"{base_url}{sep}wvs_sqli={up.quote(INJ)}"
    status, headers, body = await fetch(url)
    findings = []
    indicators = ["SQL syntax", "mysql", "psql", "sqlite", "ORA-", "SqlException", "ODBC"]
    if status >= 500 or any(k.lower() in (body or "").lower() for k in indicators):
        findings.append({
            "id": "SQLI_SURFACE",
            "severity": "Medium",
            "message": "Potential SQLi surface detected (error/stack leak).",
            "evidence": {"status": status},
            "remediation": "Use parameterized queries; disable verbose errors; input validation."
        })
    return findings

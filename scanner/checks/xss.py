import re
import urllib.parse as up
from ..http_client import fetch

PAYLOAD = "<svg onload=alert(1)>"

async def run(base_url: str):
    probe = base_url
    sep = '&' if '?' in base_url else '?'
    url = f"{probe}{sep}wvs_probe={up.quote(PAYLOAD)}"
    status, headers, body = await fetch(url)
    findings = []
    if status < 500 and re.search(re.escape(PAYLOAD), body or ""):
        findings.append({
            "id": "XSS_REFLECTED",
            "severity": "High",
            "message": "Reflected XSS: payload echoed without encoding.",
            "evidence": {"param": "wvs_probe", "payload": PAYLOAD},
            "remediation": "HTML-encode untrusted data; add CSP; validate/escape on output."
        })
    return findings

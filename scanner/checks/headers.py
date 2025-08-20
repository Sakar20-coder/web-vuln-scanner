from typing import Dict

def run(status: int, headers: Dict[str, str]):
    findings = []
    def miss(h):
        return h not in headers

    if miss("Content-Security-Policy"):
        findings.append({"id": "CSP_MISSING", "severity": "High", "message": "Missing Content-Security-Policy.",
                         "remediation": "Define a CSP to restrict sources (script-src 'self'; object-src 'none')."})
    if miss("Strict-Transport-Security"):
        findings.append({"id": "HSTS_MISSING", "severity": "Medium", "message": "Missing HSTS.",
                         "remediation": "Add Strict-Transport-Security: max-age=15552000; includeSubDomains; preload."})
    if miss("X-Frame-Options") and "Content-Security-Policy" not in headers:
        findings.append({"id": "XFO_MISSING", "severity": "Medium", "message": "Missing X-Frame-Options (or frame-ancestors in CSP).",
                         "remediation": "Set X-Frame-Options: DENY or use CSP frame-ancestors."})
    if miss("X-Content-Type-Options"):
        findings.append({"id": "XCTO_MISSING", "severity": "Low", "message": "Missing X-Content-Type-Options.",
                         "remediation": "Set X-Content-Type-Options: nosniff."})
    return findings

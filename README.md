# 🔎 Web Vulnerability Scanner (WVS)

A portfolio-ready tool that scans websites for common vulnerabilities and outputs a clean, ranked report.

## ✨ Features
- Header misconfig detection (CSP, HSTS, XFO, XCTO)
- Reflected XSS probe
- SQLi error surface detection
- Directory listing & sensitive path exposure
- Robots.txt disclosure
- HTML + JSON report output
- REST API (`/scan?url=`)

## 🚀 Quick Start
```bash
git clone https://github.com/<your-username>/web-vuln-scanner.git
cd web-vuln-scanner
pip install -r requirements.txt
python cli.py https://example.com
```

**Docker:**
```bash
docker build -t wvs .
docker run --rm -v $(pwd):/app wvs
```

**API:**
```bash
uvicorn api.server:app --reload --port 8000
```

## 🛡️ Ethics
Use responsibly. Only scan assets you own or have explicit permission for.

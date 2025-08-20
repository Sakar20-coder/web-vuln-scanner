import asyncio, json, argparse
from scanner.runner import run_all
from scanner.report import render_html

parser = argparse.ArgumentParser(description="Web Vulnerability Scanner (WVS) – MVP")
parser.add_argument("url", help="Target URL (e.g., https://example.com)")
parser.add_argument("--html", dest="html", default="report.html", help="Output HTML report path")
parser.add_argument("--json", dest="json_path", default="report.json", help="Output JSON path")

async def main():
    args = parser.parse_args()
    data = await run_all(args.url)
    with open(args.json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    path = render_html(data, args.html)
    print(f"JSON: {args.json_path}\nHTML: {path}")

if __name__ == "__main__":
    asyncio.run(main())

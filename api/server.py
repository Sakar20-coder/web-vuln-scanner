from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse
from scanner.runner import run_all

app = FastAPI(title="WVS – Web Vulnerability Scanner")

@app.get("/scan")
async def scan(url: str = Query(..., description="Target URL")):
    data = await run_all(url)
    return JSONResponse(content=data)

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from core.orchestrator import switch_mode

app = FastAPI()
app.mount("/static", StaticFiles(directory="ui/static"), name="static")

templates = Jinja2Templates(directory="ui/templates")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/run_mode")
async def run_mode(mode: str):
    try:
        switch_mode(mode)
        return {"message": f"Running in {mode} mode"}
    except ValueError as e:
        return {"error": str(e)}

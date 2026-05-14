from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from .schemas import SummarizeResponse
from .summarizer import MeetingSummarizer

app = FastAPI(title="PM AI Meeting Summarizer")
templates = Jinja2Templates(directory="app/templates")
summarizer = MeetingSummarizer()

DEFAULT_NOTES = """Project meeting about new website launch.

John: timeline is too aggressive, maybe 2 weeks delay needed
Anna: budget is already tight, no room for extra dev hours
Peter: we can outsource part of frontend work

Discussion about AWS infra, Tom will handle setup
Need to prepare demo for stakeholders next Friday

Big concern: dependencies on external vendor API
Follow-up meeting needed
"""


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "notes": DEFAULT_NOTES,
            "result": None,
            "error": None,
            "demo_mode": summarizer.use_demo_output,
        },
    )


@app.post("/summarize", response_class=HTMLResponse)
async def summarize(request: Request, notes: str = Form(...)):
    try:
        result: SummarizeResponse = summarizer.summarize(notes)

        print(result)
        return templates.TemplateResponse(
            request,
            "index.html",
            {
                "notes": notes,
                "result": result,
                "error": None,
                "demo_mode": summarizer.use_demo_output,
            },
        )
    except Exception as exc:
        return templates.TemplateResponse(
            request,
            "index.html",
            {
                "notes": notes,
                "result": None,
                "error": str(exc),
                "demo_mode": summarizer.use_demo_output,
            },
            status_code=500,
        )
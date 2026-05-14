# PM AI Meeting Summarizer

A tiny, portfolio-friendly AI project that turns messy meeting notes into a clean, structured project summary.

This project is intentionally small and practical so it can be used as a GitHub showcase piece for a Project Manager who wants to demonstrate real, hands-on AI usage.

## Why this project?

Project Managers do not need to become AI engineers to benefit from AI. But being able to show a practical AI use case — one that extracts **summary**, **decisions**, **action items**, and **risks** from raw meeting notes — is a strong signal in interviews.

This MVP focuses on exactly that.

---

## What problem does it solve?

Meetings often end with:

- messy notes
- unclear ownership
- forgotten decisions
- hidden risks

This app takes rough meeting notes or a transcript and turns them into a more useful structure:

- **Meeting Summary**
- **Decisions**
- **Action Items**
- **Risks**
- **Key Insight**

---

## Example input

Paste messy meeting notes like this:

```text
Project meeting about new website launch.

John: timeline is too aggressive, maybe 2 weeks delay needed
Anna: budget is already tight, no room for extra dev hours
Peter: we can outsource part of frontend work

Discussion about AWS infra, Tom will handle setup
Need to prepare demo for stakeholders next Friday

Big concern: dependencies on external vendor API
Follow-up meeting needed
```

## Example output

```text
Meeting Summary
- Discussed website launch timeline and resource constraints
- Explored options for handling workload (outsourcing frontend work)
- Identified risks related to external dependencies

Decisions
- Consider outsourcing frontend work to reduce internal load
- Proceed with preparation of stakeholder demo

Action Items
- Tom → Setup AWS infrastructure
- Team → Prepare demo for stakeholders (deadline: Friday)
- Project manager → Schedule follow-up meeting

Risks
- External vendor API dependency may delay progress
- Tight budget limits ability to extend development resources

Key Insight
- Timeline and budget are in conflict → requires trade-off decision
```

---

## Features

### Current MVP

- Paste meeting notes into a web form
- Generate a structured summary using AI **or** a built-in demo mode
- Show output in a clean UI
- Ship with sample input for easy testing

### Why demo mode exists

This repo includes a **demo mode** so the concept can be shown immediately without needing an API key.

That makes it easier to:

- show the project quickly
- explain the concept in an interview
- iterate later with a real LLM

---

## Tech stack

- **Python**
- **FastAPI**
- **Jinja2 templates**
- Optional **OpenAI-compatible LLM API**

---

## Project structure

```text
pm-ai-meeting-summarizer/
├── README.md
├── requirements.txt
├── .env.example
├── app/
│   ├── main.py
│   ├── prompts.py
│   ├── schemas.py
│   ├── summarizer.py
│   └── templates/
│       └── index.html
└── samples/
    └── meeting_notes_example.txt
```

---

## Setup

### 1. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate   # macOS / Linux
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. (Optional) Configure environment variables

Copy the example file:

```bash
cp .env.example .env
```

If you want to use a real model, set:

- `OPENAI_API_KEY`
- `MODEL_NAME`

If you want to use the built-in deterministic demo output, leave:

- `USE_DEMO_OUTPUT=true`

---

## Run the app

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

---

## How it works

1.  User pastes raw meeting notes
2.  App sends the notes to a summarizer service
3.  Summarizer either:
    - returns the built-in **demo result**, or
    - calls a real LLM with a structured prompt
4.  App renders the result in sections that are useful for project work

---

## Prompt strategy

The application asks the AI to extract and return:

- summary
- decisions
- action items
- risks
- key insight

This is deliberate.

The goal is not just “make a summary”.
The goal is to produce output that is actually useful for a Project Manager.

---

## Good portfolio talking points

A Project Manager could use this repo to talk about:

- identifying a real workflow problem
- defining useful AI output structure
- combining business needs with technical implementation
- understanding the importance of review and validation of AI output

That last point matters: AI-generated meeting summaries are useful, but they should still be reviewed by a human before being treated as ground truth.

---

## Nice next steps

Possible v2 ideas:

- upload `.txt` or `.docx` files
- support different summary modes (executive, standup, stakeholder update)
- export to Markdown
- save summaries to a history page
- integrate with Teams / Zoom transcripts later

---

## License

MIT

from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import anthropic

app = FastAPI(title="AI SQL Builder")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/generate", response_class=HTMLResponse)
async def generate_sql(request: Request, question: str = Form(...), schema: str = Form(...), api_key: str = Form(...)):
    client = anthropic.Anthropic(api_key=api_key)
    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": f"""Convert this natural language question to SQL.

Database Schema:
{schema}

Question: {question}

Return ONLY the SQL query, no explanation. Use standard SQL syntax."""
        }]
    )
    sql = message.content[0].text.strip().replace("```sql", "").replace("```", "").strip()
    return f'<pre style="background:#1a1a2e;color:#a0f0a0;padding:20px;border-radius:8px;white-space:pre-wrap;font-size:0.95rem;">{sql}</pre>'

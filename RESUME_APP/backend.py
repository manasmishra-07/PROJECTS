# backend.py
import os, json, re
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-1.5-flash")

PROMPT = """
You are a career assistant. 
1) Tailor the user's resume to the given job description.
2) Write a short cover letter (~180-220 words).
DO NOT invent new skills.

Inputs:
Resume:
{resume}

Job description:
{jd}

Output JSON only:
{{
  "resume": "Tailored resume here",
  "cover_letter": "Cover letter here"
}}
"""

def _clean_json(s):
    s = s.strip()
    s = re.sub(r"^```(json)?", "", s, flags=re.IGNORECASE).strip()
    s = re.sub(r"```$", "", s).strip()
    return s

def generate_outputs(resume_text, job_desc, tone="Professional"):
    prompt = PROMPT.format(resume=resume_text, jd=job_desc)
    response = model.generate_content(prompt)
    raw = response.text or ""

    try:
        data = json.loads(_clean_json(raw))
        return data.get("resume", ""), data.get("cover_letter", ""), raw
    except Exception:
        return "", raw, raw

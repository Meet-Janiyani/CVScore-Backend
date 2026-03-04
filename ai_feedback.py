import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")


def format_response(data):

    text = "STRENGTHS\n"

    for s in data["strengths"]:
        text += f"- {s}\n"

    text += "\nWEAKNESSES\n"

    for w in data["weaknesses"]:
        text += f"- {w}\n"

    text += "\nIMPROVEMENTS\n"

    for i in data["improvements"]:
        text += f"- {i}\n"

    return text


def generate_feedback(resume, job_desc, score):

    prompt = f"""
Analyze the resume against the job description.

Resume:
{resume}

Job Description:
{job_desc}

Score: {score}

Return ONLY this JSON format:

{{
"strengths": ["point1","point2","point3"],
"weaknesses": ["point1","point2","point3"],
"improvements": ["point1","point2","point3"]
}}

Rules:
- Return valid JSON only
- No explanations
- No markdown
"""

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "deepseek/deepseek-chat",
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }
    )

    data = response.json()

    print("OPENROUTER RESPONSE:", data)

    if "choices" in data:

        content = data["choices"][0]["message"]["content"]

        content = content.replace("```json", "")
        content = content.replace("```", "")
        content = content.strip()

        import json

        try:
            structured = json.loads(content)
        except Exception as e:
            print("JSON ERROR:", e)
            structured = {
                "strengths": [],
                "weaknesses": [],
                "improvements": []
            }

        return format_response(structured)

    return "AI feedback unavailable."
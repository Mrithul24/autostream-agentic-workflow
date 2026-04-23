from agent.llm import llm_call
import json
import re

def extract_details(text):
    prompt = f"""Extract name, email, and platform from this text ONLY if explicitly mentioned.

Rules:
- name: only if a real person's name is stated. Otherwise null.
- email: only if a valid email address appears. Otherwise null.
- platform: only if YouTube, Instagram, TikTok etc is mentioned. Otherwise null.
- Never guess or infer. If not clearly stated, return null.

Return ONLY raw JSON, no markdown, no explanation:
{{"name": null, "email": null, "platform": null}}

Text: {text}"""

    res = llm_call(prompt).strip()
    res = re.sub(r"```json|```", "", res).strip()

    try:
        data = json.loads(res)
        # Sanitize: reject placeholder strings
        for key in ["name", "email", "platform"]:
            val = data.get(key)
            if isinstance(val, str) and val.lower() in ["not mentioned", "none", "unknown", "null", "n/a", ""]:
                data[key] = None
        return data
    except:
        return {"name": None, "email": None, "platform": None}

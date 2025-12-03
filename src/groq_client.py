from typing import Dict, Any
from openai import OpenAI
import json
from .config import GROQ_API_KEY, GROQ_BASE_URL, GROQ_MODEL


client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url=GROQ_BASE_URL,
)


SYSTEM_SCHEMA = """
You MUST output ONLY a valid JSON object.

Format EXACTLY like this:

{
  "type": "table",
  "title": "string",
  "columns": [
    { "id": "string", "label": "string" }
  ],
  "rows": [
    { "<col_id>": "value in /root format" }
  ],
  "style": {
    "header_rows": 1,
    "show_outer_border": true
  }
}

STRICT RULES:
- NO markdown.
- NO backticks.
- NO extra text.
- NO comments.
- NO prose or explanation.
- ONLY return pure JSON.
- Replace √ with "/root ".
- Replace ∞ with "inf".
- All numbers must be strings.
"""


def try_parse_json(text: str) -> Dict[str, Any]:
    """
    Attempts to parse JSON.
    If it fails, tries to extract the JSON between { ... }.
    """
    try:
        return json.loads(text)
    except:
        # Attempt auto-repair: extract the largest {...} block
        start = text.find("{")
        end = text.rfind("}")
        if start != -1 and end != -1:
            try:
                fixed = text[start:end+1]
                return json.loads(fixed)
            except:
                pass

    raise ValueError("Model did not return valid JSON:\n" + text)


def generate_table_spec_from_prompt(prompt: str) -> Dict[str, Any]:

    response = client.responses.create(
        model=GROQ_MODEL,
        input=[
            {"role": "system", "content": SYSTEM_SCHEMA},
            {"role": "user", "content": prompt}
        ]
    )

    # Groq returns content as text
    text = response.output_text

    # Parse or auto-repair the JSON
    return try_parse_json(text)

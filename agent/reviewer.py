import os
import json
from groq import Groq

class CodeReviewer:
    def __init__(self, api_key=None):
        self.client = Groq(api_key=api_key or os.getenv("GROQ_API_KEY"))
        self.model = "llama-3.3-70b-versatile"
    
    def review_code(self, code_element):
        """Send code to Groq API and get structured review"""
        prompt = self._build_prompt(code_element)
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert code reviewer. Return ONLY valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                response_format={"type": "json_object"}
            )
            
            result = json.loads(response.choices[0].message.content)
            return self._enrich_comments(result, code_element)
        except json.JSONDecodeError as e:
            print(f"⚠️  JSON parse error for {code_element['name']}: {e}")
            return {"comments": []}
        except Exception as e:
            print(f"⚠️  Review failed for {code_element['name']}: {e}")
            return {"comments": []}
    
    def _build_prompt(self, element):
        return f"""Review this Python {element['type']}. Find bugs, security issues, performance problems, style issues, and maintainability concerns.

File: {element['file_path']}
{element['type'].capitalize()}: {element['name']}
Lines: {element['start_line']}-{element['end_line']}

```python
{element['code']}
```

Return JSON with this exact schema:
{{
  "comments": [
    {{
      "function_name": "{element['name']}",
      "line_number": <int>,
      "category": "bug|security|performance|style|maintainability",
      "severity": "critical|high|medium|low",
      "comment": "<specific issue>",
      "suggestion": "<fix or approach>",
      "confidence": <0-100>
    }}
  ]
}}

If no issues found, return {{"comments": []}}"""
    
    def _enrich_comments(self, result, element):
        """Add file path to each comment"""
        for comment in result.get("comments", []):
            comment["file_path"] = element["file_path"]
        return result

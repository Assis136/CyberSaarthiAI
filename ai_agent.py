import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY) if API_KEY else None


def analyze_incident(incident_text, language="English"):

    if not incident_text or not incident_text.strip():
        raise ValueError("Please enter a suspicious message or incident.")

    if client is None:
        raise RuntimeError("Gemini API key is missing. Check your .env file.")

    prompt = f"""
You are CyberSaarthi AI, an Indian AI-powered cyber-safety assistant.

Analyze the following suspicious message or cyber incident:

{incident_text}

Respond in {language} using simple, practical language.

Return one valid JSON object with exactly these eight fields:

1. scam_type: Possible category of the incident.
2. risk_level: LOW, MEDIUM, or HIGH.
3. explanation: Explain the assessment and reasons.
4. warning_signs: A list of suspicious indicators found.
5. safety_steps: A list of immediate actions the user should take.
6. evidence_to_preserve: A list of evidence the user should safely preserve.
7. reporting_checklist: A list of steps for reporting or seeking help.
8. complaint_draft: A complaint draft for the user's review.

Safety rules:
- Never declare fraud confirmed without sufficient evidence.
- Distinguish suspicious messages from ordinary communication.
- Do not invent facts, losses, names, dates or transaction details.
- Never request OTP, passwords, UPI PIN or banking credentials.
- Tell users not to click suspicious links or download unknown files.
- Suggest preserving screenshots, sender details, message text,
  suspicious URLs and transaction records where relevant.
- Never tell users to delete important evidence.
- For suspected financial cyber fraud in India, explain that
  they can contact helpline 1930 promptly and use cybercrime.gov.in.
- Give reporting guidance appropriate to the incident.
- Never claim that a complaint has been submitted.
- Complaint drafts must contain placeholders for unknown details.
- All lists must contain simple, useful action points.
- Do not provide harmful instructions.

Return JSON only. Do not include Markdown or additional text.
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.2
            )
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        result_text = response.text.strip()
        start = result_text.find("{")

        if start == -1:
            raise RuntimeError("Gemini did not return a JSON object.")

        result, _ = json.JSONDecoder().raw_decode(
            result_text[start:]
        )

        if not isinstance(result, dict):
            raise RuntimeError("Invalid AI response format.")

        required_fields = [
            "scam_type",
            "risk_level",
            "explanation",
            "warning_signs",
            "safety_steps",
            "evidence_to_preserve",
            "reporting_checklist",
            "complaint_draft"
        ]

        for field in required_fields:
            if field not in result:
                raise RuntimeError(
                    f"Missing AI response field: {field}"
                )

        result["risk_level"] = str(
            result["risk_level"]
        ).upper()

        if result["risk_level"] not in ["LOW", "MEDIUM", "HIGH"]:
            result["risk_level"] = "MEDIUM"

        list_fields = [
            "warning_signs",
            "safety_steps",
            "evidence_to_preserve",
            "reporting_checklist"
        ]

        for field in list_fields:
            value = result[field]

            if isinstance(value, str):
                result[field] = [value]
            elif isinstance(value, list):
                result[field] = [
                    str(item) for item in value
                ]
            else:
                raise RuntimeError(
                    f"Invalid AI response format for {field}."
                )

        return result

    except json.JSONDecodeError as error:
        raise RuntimeError(
            "Gemini returned invalid JSON."
        ) from error

    except Exception as error:
        raise RuntimeError(
            f"CyberSaarthi AI failed: {error}"
        ) from error
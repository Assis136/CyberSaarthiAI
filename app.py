from flask import Flask, render_template, request, jsonify

from ai_agent import analyze_incident
from url_inspector import inspect_url
from analytics import build_analytics

from database import (
    initialize_database,
    save_incident,
    get_incidents
)

from evidence_vault import (
    initialize_evidence_vault,
    save_evidence,
    get_evidence_records
)


# --------------------------------------------------
# APPLICATION CONFIGURATION
# --------------------------------------------------

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

# Initialize databases
initialize_database()
initialize_evidence_vault()


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

@app.route("/")
def home():
    return render_template("index.html")


# --------------------------------------------------
# AI INCIDENT ANALYZER API
# --------------------------------------------------

@app.route("/api/analyze", methods=["POST"])
def analyze():

    try:
        data = request.get_json(silent=True) or request.form

        incident_text = data.get("incident_text", "").strip()
        language = data.get("language", "English")

        if not incident_text:
            return jsonify({
                "success": False,
                "error": "Please enter a suspicious message or incident."
            }), 400

        if len(incident_text) > 10000:
            return jsonify({
                "success": False,
                "error": "Please enter text shorter than 10,000 characters."
            }), 400

        allowed_languages = [
            "English",
            "Kannada",
            "Hindi"
        ]

        if language not in allowed_languages:
            language = "English"

        analysis = analyze_incident(
            incident_text,
            language
        )

        incident_id = save_incident(
            incident_text,
            analysis
        )

        return jsonify({
            "success": True,
            "incident_id": incident_id,
            "analysis": analysis
        })

    except RuntimeError as error:

        return jsonify({
            "success": False,
            "error": str(error)
        }), 500

    except Exception:

        app.logger.exception("Incident analysis failed")

        return jsonify({
            "success": False,
            "error": "Something went wrong. Please try again."
        }), 500


# --------------------------------------------------
# SUSPICIOUS URL INSPECTOR API
# --------------------------------------------------

@app.route("/api/inspect-url", methods=["POST"])
def inspect_suspicious_url():

    try:
        data = request.get_json(silent=True) or {}

        url = data.get("url", "")

        if not isinstance(url, str) or not url.strip():

            return jsonify({
                "success": False,
                "error": "Please enter a URL to inspect."
            }), 400

        result = inspect_url(url)

        return jsonify({
            "success": True,
            "result": result
        })

    except ValueError as error:

        return jsonify({
            "success": False,
            "error": str(error)
        }), 400

    except Exception:

        app.logger.exception("URL inspection failed")

        return jsonify({
            "success": False,
            "error": "URL inspection failed. Please try again."
        }), 500


# --------------------------------------------------
# INCIDENT HISTORY API
# --------------------------------------------------

@app.route("/api/history", methods=["GET"])
def history():

    try:
        incidents = get_incidents()

        history_data = []

        for incident in incidents:

            history_data.append({
                "id": incident["id"],
                "incident_text": incident["incident_text"],
                "scam_type": incident["scam_type"],
                "risk_level": incident["risk_level"],
                "explanation": incident["explanation"],
                "warning_signs": incident["warning_signs"],
                "safety_steps": incident["safety_steps"],
                "evidence_to_preserve": incident["evidence_to_preserve"],
                "reporting_checklist": incident["reporting_checklist"],
                "complaint_draft": incident["complaint_draft"],
                "created_at": incident["created_at"]
            })

        return jsonify({
            "success": True,
            "history": history_data
        })

    except Exception:

        app.logger.exception("History retrieval failed")

        return jsonify({
            "success": False,
            "error": "Could not load incident history."
        }), 500


# --------------------------------------------------
# EVIDENCE VAULT API
# --------------------------------------------------

@app.route("/api/evidence", methods=["POST"])
def add_evidence():

    try:
        data = request.get_json(silent=True) or {}

        evidence_id = save_evidence(
            data.get("case_title", ""),
            data.get("evidence_type", ""),
            data.get("evidence_reference", ""),
            data.get("notes", "")
        )

        return jsonify({
            "success": True,
            "message": "Evidence record saved successfully.",
            "evidence_id": evidence_id
        }), 201

    except ValueError as error:

        return jsonify({
            "success": False,
            "error": str(error)
        }), 400

    except Exception:

        app.logger.exception("Evidence saving failed")

        return jsonify({
            "success": False,
            "error": "Could not save evidence."
        }), 500


@app.route("/api/evidence", methods=["GET"])
def evidence_history():

    try:
        records = get_evidence_records()

        evidence_data = []

        for record in records:

            evidence_data.append({
                "id": record["id"],
                "case_title": record["case_title"],
                "evidence_type": record["evidence_type"],
                "evidence_reference": record["evidence_reference"],
                "notes": record["notes"],
                "created_at": record["created_at"]
            })

        return jsonify({
            "success": True,
            "evidence": evidence_data
        })

    except Exception:

        app.logger.exception("Evidence retrieval failed")

        return jsonify({
            "success": False,
            "error": "Could not load evidence records."
        }), 500


# --------------------------------------------------
# CYBER SAFETY ANALYTICS API
# --------------------------------------------------

@app.route("/api/analytics", methods=["GET"])
def analytics_dashboard():

    try:
        incidents = get_incidents()

        analytics_data = build_analytics(incidents)

        return jsonify({
            "success": True,
            "analytics": analytics_data
        })

    except Exception:

        app.logger.exception("Analytics generation failed")

        return jsonify({
            "success": False,
            "error": "Could not generate analytics."
        }), 500


# --------------------------------------------------
# APPLICATION HEALTH CHECK
# --------------------------------------------------

@app.route("/health", methods=["GET"])
def health():

    return jsonify({
        "status": "running",
        "application": "CyberSaarthi AI",
        "features": [
            "AI Incident Analyzer",
            "Suspicious URL Inspector",
            "Incident History",
            "Evidence Vault",
            "Cyber Safety Analytics"
        ]
    })


# --------------------------------------------------
# RUN APPLICATION
# --------------------------------------------------

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
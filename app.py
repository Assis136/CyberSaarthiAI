from flask import Flask, render_template, request, jsonify
from ai_agent import analyze_incident
from database import (
    initialize_database,
    save_incident,
    get_incidents
)

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

# Initialize and safely upgrade SQLite database
initialize_database()


@app.route("/")
def home():
    return render_template("index.html")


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

        allowed_languages = ["English", "Kannada", "Hindi"]

        if language not in allowed_languages:
            language = "English"

        # Analyze incident using Gemini AI
        analysis = analyze_incident(incident_text, language)

        # Save all eight AI fields
        incident_id = save_incident(incident_text, analysis)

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


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "running",
        "application": "CyberSaarthi AI"
    })


if __name__ == "__main__":
    app.run(debug=True)
🛡️ CyberSaarthi AI

A Personal AI Cyber-Safety Assistant for Everyone

CyberSaarthi AI is an AI-powered cyber-safety assistant designed to help people identify suspicious digital messages, understand potential cyber threats and take informed safety actions.

Built for a safer digital India 🇮🇳

🚀 Key Features

- AI-Powered Incident Analysis: Analyze suspicious SMS messages, WhatsApp messages, emails and reported cyber incidents.
- Risk Assessment: Classify potential threats into LOW, MEDIUM and HIGH risk levels.
- Warning Sign Detection: Explain suspicious patterns and indicators.
- Safety Recommendations: Provide practical steps to protect users.
- Evidence Preservation: Explain what evidence users should safely preserve.
- Reporting Guidance: Provide a reporting checklist for suspected cyber incidents.
- Complaint Draft Generator: Generate editable complaint drafts for user review.
- Multilingual Support: English, Kannada and Hindi analysis.
- Incident History: Store previous analyses using SQLite.
- Cyber Safety Dashboard: Display incident statistics and analysis reports.

🧰 Technology Stack

Technology| Purpose
Python| Backend programming
Flask| Web application framework
Google Gemini API| AI-powered analysis
SQLite| Incident history database
HTML| Dashboard structure
CSS| Dashboard design
JavaScript| Frontend functionality

📂 Project Structure

CyberSaarthiAI/
│
├── app.py
├── ai_agent.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
├── static/
│
└── cybersaarthi.db

The virtual environment and ".env" file are kept locally and must not be uploaded to GitHub.

⚙️ Installation and Setup

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL
cd CyberSaarthiAI

2. Create a virtual environment

python -m venv .venv

Activate it on Windows:

.venv\Scripts\Activate.ps1

3. Install dependencies

python -m pip install -r requirements.txt

4. Configure the Gemini API key

Create a ".env" file in the project root:

GEMINI_API_KEY=YOUR_GEMINI_API_KEY

Never publish your actual API key.

5. Run the application

python app.py

Open your browser:

http://127.0.0.1:5000

🔍 How It Works

1. The user enters a suspicious message or describes a cyber incident.
2. The user selects an analysis language.
3. The Flask backend sends the incident to the Gemini AI service.
4. The AI returns a structured assessment.
5. CyberSaarthi AI displays the risk level, warning signs and safety recommendations.
6. The analysis is stored in the SQLite database.
7. The user can review the generated complaint draft and incident history.

📊 AI Analysis Output

The system provides eight analysis fields:

1. Scam type
2. Risk level
3. Explanation
4. Warning signs
5. Immediate safety steps
6. Evidence to preserve
7. Reporting checklist
8. Complaint draft

🇮🇳 Cybercrime Reporting in India

For suspected financial cyber fraud:

- Call 1930 promptly.
- Visit the official "National Cyber Crime Reporting Portal" (https://cybercrime.gov.in/).

🔐 Security and Responsible AI

- Never enter OTPs, UPI PINs, passwords or banking credentials into the application.
- Do not click suspicious links or download unknown attachments.
- AI assessments are guidance, not confirmed fraud verdicts.
- Users should independently verify suspicious communications.
- Complaint drafts are generated for user review and are not automatically submitted.
- Do not use real sensitive personal or banking information in demonstrations.

🎯 Project Objective

The objective of CyberSaarthi AI is to make cyber-safety guidance more accessible through an easy-to-use, multilingual AI assistant that helps people recognize potential digital threats and respond safely.

👨‍💻 Developed For

Homingo Hack Days 2026 — Agents Track

Project: CyberSaarthi AI

Tagline: Understand. Detect. Protect.

---

Building awareness and encouraging safer digital decisions for everyone.
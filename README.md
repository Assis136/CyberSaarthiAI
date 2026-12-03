🛡️ CyberSaarthi AI

A Personal AI Cyber-Safety Assistant for Everyone

Understand. Detect. Protect.

CyberSaarthi AI is an AI-powered, multilingual cyber-safety assistant that helps people identify suspicious digital messages, understand potential cyber threats, and take safer actions.

Built for a safer digital India 🇮🇳

🚀 Key Features

- AI-powered incident analysis: Analyze suspicious SMS, WhatsApp messages, emails, and reported cyber incidents.
- Risk assessment: Classify potential threats as LOW, MEDIUM, or HIGH risk.
- Warning sign detection: Explain suspicious patterns and indicators.
- Safety recommendations: Provide practical steps to protect users.
- Evidence preservation: Explain what evidence users should safely preserve.
- Reporting guidance: Provide a checklist for reporting suspected cyber incidents.
- Complaint draft generator: Generate editable complaint drafts for user review.
- Multilingual support: English, Kannada, and Hindi.
- Incident history: Store previous analyses using SQLite.
- Cyber Safety Dashboard: Display incident statistics and analysis reports.

🧰 Technology Stack

Technology| Purpose
Python| Backend programming
Flask| Web application framework
Google Gemini API| AI-powered analysis
SQLite| Incident history database
HTML| Dashboard structure
CSS| Dashboard styling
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
└── templates/
    └── index.html

The SQLite database is created locally when the application runs. The ".env" file and virtual environment are kept locally and excluded from GitHub.

⚙️ Installation and Setup

1. Clone the repository

git clone https://github.com/Assis136/CyberSaarthiAI.git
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
5. CyberSaarthi AI displays the risk level, warning signs, and safety recommendations.
6. The analysis is stored in the SQLite database.
7. The user can review the complaint draft and incident history.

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

- Never enter OTPs, UPI PINs, passwords, or banking credentials into the application.
- Do not click suspicious links or download unknown attachments.
- AI assessments are guidance, not confirmed fraud verdicts.
- Independently verify suspicious communications.
- Complaint drafts are generated for user review and are not automatically submitted.
- Use synthetic examples rather than real sensitive personal or banking information in demonstrations.

🎯 Project Objective

CyberSaarthi AI aims to make cyber-safety guidance more accessible through an easy-to-use multilingual assistant that helps people recognize potential digital threats and respond safely.

🏆 Developed For

Homingo Hack Days 2026 — Agents Track

Project: CyberSaarthi AI

Tagline: Understand. Detect. Protect.

---

Building awareness and encouraging safer digital decisions for everyone.
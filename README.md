🛡️ CyberSaarthi AI

A Personal AI Cyber-Safety Assistant for Everyone

Understand. Detect. Protect.

CyberSaarthi AI is an AI-powered, multilingual cyber-safety assistant designed to help people identify suspicious digital messages, understand potential cyber threats, and take safer actions.

Built for a safer digital India 🇮🇳

🚀 Project Overview

Cyber fraud and online scams affect people from different backgrounds and levels of digital experience. Many users struggle to identify suspicious messages, understand warning signs, preserve evidence, and know where to report cybercrime.

CyberSaarthi AI aims to make cyber-safety assistance easier to understand and access through an AI-powered web application.

Hackathon: Homingo Hack Days 2026
Track: Agents
Challenge: A3 – A personal staff for everyone
Project: CyberSaarthi AI

✨ Key Features

1. AI-Powered Incident Analyzer
   
   - Analyze suspicious SMS messages, WhatsApp messages, emails, and reported cyber incidents.
   - Generate structured AI-assisted assessments.

2. Risk Assessment
   
   - Classify potential threats as LOW, MEDIUM, or HIGH risk.

3. Warning Sign Detection
   
   - Explain suspicious patterns and possible indicators of cyber fraud.

4. Safety Recommendations
   
   - Provide practical steps to help users respond safely.

5. URL Inspector
   
   - Examine URL structures for suspicious characteristics.
   - Provide a preliminary risk score and risk category.

6. Evidence Vault
   
   - Save evidence references, case titles, evidence types, and notes.
   - Maintain saved evidence records.

7. Incident History
   
   - Store and review previous AI-analyzed incidents using SQLite.

8. Analytics Dashboard
   
   - Display incident statistics, risk distribution, trends, and recommendations.

9. Complaint Draft Generator
   
   - Generate editable complaint drafts for users to review.

10. Multilingual Support
    
    - Support English, Kannada, and Hindi for AI-assisted analysis.

11. Cyber Safety Centre
    
    - Provide cyber-safety awareness and guidance for users.

🧰 Technology Stack

Technology| Purpose
Python| Backend programming
Flask| Web application framework
Google Gemini API| AI-powered incident analysis
SQLite| Local incident and evidence storage
HTML| Dashboard structure
CSS| Dashboard styling
JavaScript| Frontend functionality
Git and GitHub| Version control and source-code hosting

📂 Project Structure

CyberSaarthiAI/
│
├── app.py
├── ai_agent.py
├── database.py
├── analytics.py
├── evidence_vault.py
├── url_inspector.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── templates/
    └── index.html

The SQLite database is created locally when the application runs. The ".env" file, virtual environment, and local database files are excluded from GitHub.

⚙️ Installation and Setup

1. Clone the repository

git clone https://github.com/Assis136/CyberSaarthiAI.git
cd CyberSaarthiAI

2. Create a virtual environment

python -m venv .venv

Activate it on Windows PowerShell:

.venv\Scripts\Activate.ps1

3. Install dependencies

python -m pip install -r requirements.txt

4. Configure the Gemini API key

Create a ".env" file in the project root directory:

GEMINI_API_KEY=YOUR_GEMINI_API_KEY

Replace the placeholder with your own API key.

Never publish your actual API key or commit your ".env" file to GitHub.

5. Run the application

python app.py

Open the application in your browser:

http://127.0.0.1:5000

🔄 How It Works

1. The user enters a suspicious message or describes a cyber incident.
2. The user selects an analysis language.
3. The Flask backend processes the request and communicates with the Gemini AI service.
4. The AI generates a structured assessment.
5. CyberSaarthi AI displays the risk level, explanation, warning signs, and safety recommendations.
6. The analysis is stored in the local SQLite database.
7. Users can review incident history and prepare complaint drafts.
8. Users can inspect suspicious URLs, save evidence references, and view incident analytics.

📊 AI Analysis Output

The incident analyzer provides eight structured fields:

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
- Visit the official National Cyber Crime Reporting Portal: https://cybercrime.gov.in/

Users should never share OTPs, passwords, UPI PINs, or banking credentials with anyone claiming to provide assistance.

🔐 Responsible AI and Limitations

- AI assessments are preliminary assistance, not guaranteed scam detection.
- URL inspection uses structural indicators and does not guarantee that a website is safe or malicious.
- Users should independently verify suspicious links, messages, and requests.
- Complaint drafts are provided for user review; the application does not automatically file police complaints.
- Evidence Vault stores evidence references and notes; it is not a secure file-upload or forensic evidence-storage service.
- Users should avoid entering passwords, OTPs, PINs, or other confidential information.
- AI analysis requests are processed through the configured Gemini service.

🎯 Project Goal

CyberSaarthi AI aims to make cyber-safety awareness and first-response assistance more accessible, understandable, and practical for everyone.

Understand. Detect. Protect.

Developed for Homingo Hack Days 2026 – Agents Track.
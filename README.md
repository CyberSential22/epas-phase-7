# Automated Event Planner and Approval System - Phase 7

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.x-lightgrey?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Supabase-blue?logo=postgresql&logoColor=white)](https://supabase.com/)
[![Git](https://img.shields.io/badge/Git-Managed-orange?logo=git&logoColor=white)](https://github.com/CyberSential22/epas-phase-7)
[![AI-Assisted](https://img.shields.io/badge/AI--Assisted-Development-brightgreen?logo=openai&logoColor=white)](https://github.com/CyberSential22/epas-phase-7)

## 📝 Executive Summary
The **Automated Event Planner and Approval System (EPAS)** is a digital transformation initiative designed for **JNU Jaipur**. Its primary goal is to digitize institutional workflows, replacing antiquated paper-based approval processes with a transparent, efficient, and auditable digital system (referencing Section 3.2 of the project synopsis). 

**Phase 7** represents the culminating milestone of the project, delivering a final stabilized, security-hardened, and performance-optimized version ready for production deployment across the institution.

## 🚀 Phase 7 Scope
This repository contains the complete, production-ready system with the following enhancements:
- **Security Hardening**: Implementation of CSRF protection, IP-based rate limiting, input validation/sanitization, and secure session management.
- **Performance Optimization**: Advanced query optimization using SQLAlchemy, structural caching, and static asset minification/caching.
- **Robustness**: Comprehensive global error handling and structured logging with file rotation.
- **UX/UI Refinements**: Final polish on accessibility, responsive design, and intuitive navigation.
- **DevOps Ready**: Complete configuration for multi-tier deployment (Frontend Proxy, Backend, Database).

## 🛠 Tech Stack
- **Backend**: Python 3.8+, Flask 2.x, Gunicorn
- **Database**: PostgreSQL (via Supabase)
- **ORM**: SQLAlchemy
- **Templating**: Jinja2
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Security**: Flask-WTF, Flask-Limiter, Werkzeug Security
- **Deployment**: Vercel (Frontend), Render (Backend), Supabase (Storage/DB)

## 📥 Installation Guide

### 1. Clone the Repository
```bash
git clone https://github.com/CyberSential22/epas-phase-7.git
cd epas-phase-7
```

### 2. Set Up Virtual Environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On Linux/macOS
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
Create a `.env` file in the root directory and add the following:
```env
FLASK_APP=run.py
FLASK_ENV=production
SECRET_KEY=your_secure_secret_key
DATABASE_URL=postgresql://postgres:password@db.supabase.co:5432/postgres
ENABLE_PROXY_FIX=True
```

### 5. Run Locally
```bash
flask run
```

## 📁 Project Structure
```text
epas-phase-7/
├── app/                    # Core Application Logic
│   ├── blueprints/         # Modular Routes (Auth, Admin, Faculty, etc.)
│   ├── models/             # Database Schemas (SQLAlchemy)
│   ├── services/           # Business Logic
│   ├── static/             # CSS, JS, and Images
│   ├── templates/          # Jinja2 HTML Templates
│   ├── utils/              # Helpers (Logger, IP, Audit)
│   ├── config.py           # Production/Dev Configurations
│   └── __init__.py         # App Factory
├── instance/               # Local DB/Logs (Git Ignored)
├── tests/                  # Unit and Integration Tests
├── requirements.txt        # Python Dependencies
├── vercel.json             # Frontend Proxy Config
├── run.py                  # Entry Point
└── README.md               # Project Documentation
```

## 🌐 Deployment Overview
The system is designed for a modern distributed architecture:
- **Vercel**: Serves as the global entry point (Edge Proxy), rewriting traffic to the backend and providing SSL termination.
- **Render**: Hosts the Flask backend service using Gunicorn for robust request handling.
- **Supabase**: Provides a high-performance PostgreSQL database with managed backups and scaling.

## 🤝 Acknowledgments
Developed by the project team at **JNU Jaipur**:
- **Kashif Shaikh** (Lead Developer)
- **Aditya Gond** (DevOps & Testing)
- **Yaduvansh Singh Ranawat** (UI/UX & Documentation)

**Guidance**: Ms. Saumya

*This project strictly adheres to Section 6.5 of the technical report regarding the ethical use of AI-assisted tools for research, debugging, and documentation while maintaining full student ownership of the core system design.*

## 📜 License
This project is licensed under the **MIT License** - see the LICENSE file for details.

# 🛡️ MedShield Edge AI
### AI-Powered Encrypted Traffic Anomaly Detection for Healthcare Networks

---

[![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/Frontend-React-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://reactjs.org/)
[![Scikit-Learn](https://img.shields.io/badge/AI-Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![Docker](https://img.shields.io/badge/Deployment-Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)

**MedShield Edge AI** is a privacy-preserving cybersecurity platform designed to protect hospital networks at the edge. It detects threats in **encrypted traffic (TLS/SSL)** without decryption—ensuring 100% HIPAA compliance while maintaining a high security posture for mission-critical medical devices (CT Scanners, MRI, Ventilators, etc.).

---

## ✨ Key Features

- 🕵️ **Privacy-Preserving Detection**: Analyzes TLS metadata (packet size, timing, frequency) to find threats without ever seeing patient data.
- 🤖 **AI Anomaly Engine**: Uses **Isolation Forest** algorithms to detect zero-day attacks and lateral movement.
- 🏥 **Medical Device Inventory**: Automated discovery and risk scoring for all connected medical IoT (IoMT).
- ⚡ **Real-Time Response**: Auto-blocking of suspicious IPs using `iptables` at the edge gateway.
- 📊 **Unified Dashboard**: Premium React-based security dashboard for real-time monitoring and alert triage.

---

## 🛠️ Core Tech Stack

### 🔐 Cybersecurity & Networking
- **Capture**: Scapy / PyShark (Traffic sniffing)
- **Encryption**: TLS/SSL pattern analysis (Zero decryption)
- **Hardening**: iptables (Automated Firewall rules)
- **Identity**: OpenSSL for automated key rotation

### 🤖 AI / Machine Learning
- **Core ML**: Scikit-Learn (Isolation Forest, One-Class SVM)
- **Modeling**: PyTorch (Advanced behavior modeling)
- **Pipeline**: Feature extraction from encrypted metadata

### 🖥️ Backend & Monitoring
- **API Engine**: FastAPI (High performance, async)
- **Database**: PostgreSQL (Policy & metadata storage)
- **Logging**: Streamlit (Live dashboard) / PostgreSQL
- **Streaming**: Kafka / RabbitMQ (Future real-time scale)

---

## 📂 Project Structure

```bash
hackthon/
├── docs/                           # 📄 Detailed Documentation
│   ├── 01_PRD.md                   # Product Requirements Document
│   ├── 02_PROJECT_PLANNING.md      # System Architecture & Planning
│   ├── 03_SPRINT_TASKS.md          # Role-based Task Board
│   ├── 04_INTEGRATION_GUIDE.md     # Cyber + Dev Connection Guide
│   ├── CYBER_TASKS.md              # 🔒 Specific Cyber Lead tasks
│   └── DEV_TASKS.md                # 💻 Specific Developer tasks
│
├── medshield-edge-ai/             # 🖥️ Security Dashboard (React + Vite)
│   └── src/                        # Frontend source code
│
├── network_monitor_project/       # 🔒 Cyber Lead Module (Sniffing & Backend)
│   ├── sniffer.py                  # Packet capture (Scapy)
│   ├── backend.py                  # FastAPI implementation
│   └── firewall.py                 # iptables automation logic
│
├── ai_engine/                     # 🤖 AI/ML Module
│   ├── model.py                    # Isolation Forest logic
│   └── feature_extractor.py        # Metadata-to-feature conversion
│
└── docker-compose.yml             # ⚙️ Orchestration (Orchestrate DB/API/Web)
```

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.10+
- Node.js & npm (for dashboard)
- Docker (for database and containerization)

### 2. Quick Setup (Development)

**Backend Setup:**
```bash
cd network_monitor_project
pip install -r requirements.txt
python backend.py
```

**Frontend Setup:**
```bash
cd medshield-edge-ai
npm install
npm run dev
```

---

## 👥 Team Roles

| Role | Person | Responsibilities |
| :--- | :--- | :--- |
| **🔒 Cybersecurity Lead** | **Kunal** | Packet sniffing, Firewall automation, TLS analysis |
| **🤖 AI Lead** | **Vanshika** | Anomaly detection algorithms, ML feature pipeline |
| **💻 Full-Stack Developer** | **Parikshit (BuckyBanaz)** | Dashboard API, System Integration, Database & Frontend |

---

## 🔗 Documentation Links

Check out the detailed documentation for each role:
- [01_PRD.md](file:///c:/Users/Parikshit/Desktop/workspace/hackthon/docs/01_PRD.md)
- [02_PROJECT_PLANNING.md](file:///c:/Users/Parikshit/Desktop/workspace/hackthon/docs/02_PROJECT_PLANNING.md)
- [03_SPRINT_TASKS.md](file:///c:/Users/Parikshit/Desktop/workspace/hackthon/docs/03_SPRINT_TASKS.md)
- [04_INTEGRATION_GUIDE.md](file:///c:/Users/Parikshit/Desktop/workspace/hackthon/docs/04_INTEGRATION_GUIDE.md)

---

> Built with ❤️ for the Hackathon by BuckyBanaz & Team.

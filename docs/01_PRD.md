# 📋 Product Requirements Document (PRD)
## MedShield Edge AI — AI-Powered Encrypted Traffic Anomaly Detection for Healthcare

---

| Field              | Details                                             |
|--------------------|-----------------------------------------------------|
| **Product Name**   | MedShield Edge AI                                   |
| **Version**        | v1.0 (Hackathon MVP)                                |
| **Date**           | March 9, 2026                                       |
| **Team**           | Cybersecurity Lead + Full-Stack Developer            |
| **Category**       | Healthcare Cybersecurity · AI/ML · Edge Computing    |

---

## 1. Executive Summary

**MedShield Edge AI** is a privacy-preserving, AI-powered cybersecurity platform designed to protect hospital networks at the edge. It detects anomalies in **encrypted traffic (TLS/SSL)** without decrypting patient data — maintaining HIPAA compliance while stopping threats in real-time.

### 🎯 One-Liner
> *"Detect cyber threats in hospital networks by analyzing encrypted traffic patterns — without ever seeing patient data."*

### Why This Matters
- **90%+** of hospital traffic is now encrypted (TLS 1.3)
- Traditional IDS/firewalls **cannot inspect encrypted packets** without breaking compliance
- Healthcare is the **#1 targeted industry** for ransomware attacks
- **HIPAA** requires encryption — but also requires threat detection
- MedShield solves this paradox with **metadata-based AI anomaly detection**

---

## 2. Problem Statement

### The Core Problem
Hospitals need to monitor network traffic for cyber threats, but **cannot decrypt** the traffic because:
1. Patient data is protected under **HIPAA** regulations
2. Decrypting TLS traffic creates massive **compliance and liability risks**
3. Medical devices (CT scanners, MRI, ventilators) use proprietary protocols
4. IoT devices have **limited security** and are easily compromised

### Current Gap
| Traditional Security               | MedShield Edge AI                        |
|------------------------------------|------------------------------------------|
| Decrypts traffic to inspect        | Analyzes encrypted traffic metadata      |
| Breaks HIPAA compliance            | Fully HIPAA-compliant                    |
| Centralized cloud processing       | Edge-deployed at hospital gateway        |
| Reactive (post-breach)             | Proactive (real-time AI detection)       |
| No medical device awareness        | Medical device inventory & risk scoring  |

---

## 3. Product Vision

### System Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        MedShield Edge AI                                │
│                                                                         │
│  ┌──────────┐   ┌──────────────┐   ┌────────────────┐   ┌───────────┐  │
│  │ Hospital  │──▶│ Packet       │──▶│ AI Anomaly     │──▶│ Trust     │  │
│  │ Network   │   │ Capture      │   │ Detection      │   │ Score     │  │
│  │ (Router)  │   │ (PyShark)    │   │ (Isolation     │   │ Engine    │  │
│  │           │   │              │   │  Forest)       │   │           │  │
│  └──────────┘   └──────────────┘   └────────────────┘   └─────┬─────┘  │
│                                                               │        │
│                    ┌──────────────────────────────────────────┤        │
│                    ▼                    ▼                     ▼        │
│           ┌──────────────┐   ┌──────────────┐   ┌──────────────┐      │
│           │ FastAPI       │   │ Security     │   │ Firewall     │      │
│           │ Backend       │   │ Dashboard    │   │ Auto-Block   │      │
│           │              │   │ (React)      │   │ (iptables)   │      │
│           └──────┬───────┘   └──────────────┘   └──────────────┘      │
│                  │                                                     │
│           ┌──────▼───────┐                                            │
│           │ PostgreSQL   │                                            │
│           │ + Logs       │                                            │
│           └──────────────┘                                            │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 4. Target Users

| User Persona          | Role                        | Needs                                         |
|-----------------------|-----------------------------|-----------------------------------------------|
| **Hospital IT Admin** | Network administrator       | Real-time visibility into threats              |
| **CISO**              | Chief Info Security Officer | Compliance reports, risk scoring               |
| **Biomedical Eng.**   | Medical device manager      | Device inventory, firmware status              |
| **SOC Analyst**       | Security Operations Center  | Alert triage, log analysis, incident response  |

---

## 5. Functional Requirements

### FR-1: Encrypted Traffic Capture & Analysis
| ID    | Requirement                                               | Priority | Owner           |
|-------|-----------------------------------------------------------|----------|-----------------|
| FR-1.1| Capture network packets using Scapy/PyShark               | P0       | 🔒 Cyber        |
| FR-1.2| Extract metadata (packet size, timing, frequency, ports)  | P0       | 🔒 Cyber        |
| FR-1.3| Send captured data to FastAPI backend via REST             | P0       | 🔒 Cyber        |
| FR-1.4| Support TLS 1.2/1.3 traffic pattern recognition           | P1       | 🔒 Cyber        |
| FR-1.5| Log all captured traffic metadata to PostgreSQL           | P1       | 💻 Dev          |

### FR-2: AI Anomaly Detection Engine
| ID    | Requirement                                               | Priority | Owner           |
|-------|-----------------------------------------------------------|----------|-----------------|
| FR-2.1| Implement Isolation Forest for anomaly detection          | P0       | 💻 Dev          |
| FR-2.2| Feature extraction pipeline (packet size, timing, freq)   | P0       | 🔒 Cyber + Dev  |
| FR-2.3| Anomaly score calculation (0-100 scale)                   | P0       | 💻 Dev          |
| FR-2.4| Configurable threshold (default: 65)                      | P1       | 💻 Dev          |
| FR-2.5| Model retraining capability (24h interval)                | P2       | 💻 Dev          |
| FR-2.6| One-Class SVM as secondary model (optional)               | P2       | 💻 Dev          |

### FR-3: Trust Score Engine
| ID    | Requirement                                               | Priority | Owner           |
|-------|-----------------------------------------------------------|----------|-----------------|
| FR-3.1| Calculate device-level trust scores                       | P1       | 💻 Dev          |
| FR-3.2| Session-level risk assessment                             | P1       | 💻 Dev          |
| FR-3.3| Historical behavior baseline per device                   | P2       | 💻 Dev          |

### FR-4: Firewall & Auto-Block
| ID    | Requirement                                               | Priority | Owner           |
|-------|-----------------------------------------------------------|----------|-----------------|
| FR-4.1| Auto-block IPs with anomaly score > threshold             | P0       | 🔒 Cyber        |
| FR-4.2| Maintain blocked IP list (JSON + DB)                      | P0       | 🔒 Cyber        |
| FR-4.3| iptables rule generation from AI decisions                | P1       | 🔒 Cyber        |
| FR-4.4| Manual firewall rule management via UI                    | P1       | 💻 Dev          |
| FR-4.5| AI-generated rule labeling ("AI Auto-Block")              | P1       | 💻 Dev          |

### FR-5: Security Dashboard (Frontend)
| ID    | Requirement                                               | Priority | Owner           |
|-------|-----------------------------------------------------------|----------|-----------------|
| FR-5.1| Real-time dashboard with MetricCards                      | P0       | 💻 Dev          |
| FR-5.2| Encrypted Traffic Anomaly Score chart (live updating)     | P0       | 💻 Dev          |
| FR-5.3| Suspicious IP table with risk levels                      | P0       | 💻 Dev          |
| FR-5.4| Network heatmap visualization                             | P1       | 💻 Dev          |
| FR-5.5| Alert timeline with severity levels                       | P0       | 💻 Dev          |
| FR-5.6| Device inventory page with risk badges                    | P0       | 💻 Dev          |
| FR-5.7| Firewall rules management page                            | P1       | 💻 Dev          |
| FR-5.8| System logs viewer with filtering                         | P1       | 💻 Dev          |
| FR-5.9| Settings page (AI config, notifications, storage)         | P2       | 💻 Dev          |
| FR-5.10| Architecture visualization page                          | P1       | 💻 Dev          |

### FR-6: Backend API
| ID    | Requirement                                               | Priority | Owner           |
|-------|-----------------------------------------------------------|----------|-----------------|
| FR-6.1| POST /packet — receive captured packet data               | P0       | 🔒 Cyber + Dev  |
| FR-6.2| GET /alerts — fetch security alerts                       | P1       | 💻 Dev          |
| FR-6.3| GET /devices — fetch device inventory                     | P1       | 💻 Dev          |
| FR-6.4| GET /stats — dashboard statistics                         | P1       | 💻 Dev          |
| FR-6.5| POST /firewall/rules — manage firewall rules              | P1       | 💻 Dev          |
| FR-6.6| GET /logs — fetch system logs                             | P2       | 💻 Dev          |
| FR-6.7| WebSocket for real-time traffic updates                   | P2       | 💻 Dev          |

---

## 6. Non-Functional Requirements

| Category          | Requirement                                                        |
|-------------------|--------------------------------------------------------------------|
| **Privacy**       | Zero decryption — only metadata analysis. HIPAA compliant.         |
| **Performance**   | Packet processing latency < 100ms                                  |
| **Scalability**   | Handle 10K+ packets/sec on edge hardware                           |
| **Availability**  | System must work offline (edge deployment)                         |
| **Security**      | TLS for all internal communications                                |
| **Deployment**    | Docker containerized, edge-deployable                              |
| **OS Support**    | Linux primary (Ubuntu 22.04), simulated on Windows for dev         |

---

## 7. Tech Stack Summary

| Layer                  | Technology                              | Purpose                          |
|------------------------|-----------------------------------------|----------------------------------|
| **Packet Capture**     | Scapy, PyShark                          | Network traffic sniffing         |
| **AI/ML**              | Scikit-learn (Isolation Forest)         | Anomaly detection                |
| **Backend API**        | FastAPI (migration from Flask)          | REST API layer                   |
| **Frontend**           | React + Vite + TypeScript + Tailwind    | Security dashboard               |
| **UI Components**      | shadcn/ui + Radix UI + Recharts         | Charts, tables, badges           |
| **Database**           | PostgreSQL                              | Metadata & policy storage        |
| **Firewall**           | iptables                                | Auto-blocking                    |
| **Encryption**         | OpenSSL                                 | Key rotation & TLS management    |
| **Containerization**   | Docker                                  | Deployment                       |
| **Message Queue**      | Kafka/RabbitMQ (future)                 | Real-time streaming              |

---

## 8. Success Metrics (Hackathon Demo)

| Metric                                   | Target           |
|------------------------------------------|------------------|
| **Live packet capture → dashboard**      | Working demo     |
| **AI anomaly detection accuracy**        | ≥ 90%            |
| **Auto-block response time**             | < 2 seconds      |
| **Dashboard real-time updates**          | Every 3 seconds  |
| **Zero patient data exposure**           | 100% compliance  |
| **Number of device types monitored**     | ≥ 5 types        |
| **End-to-end pipeline working**          | Full demo flow   |

---

## 9. Risk Assessment

| Risk                                    | Impact | Probability | Mitigation                                     |
|-----------------------------------------|--------|-------------|------------------------------------------------|
| AI model false positives               | High   | Medium      | Configurable thresholds + manual override      |
| Network permission issues              | High   | High        | Run packet capture with admin/root privileges  |
| Flask → FastAPI migration complexity    | Medium | Low         | Endpoints are simple, direct port              |
| Real-time performance on edge hardware  | Medium | Medium      | Optimize feature extraction pipeline           |
| Demo environment limitations           | Low    | High        | Simulate hospital network with mock data       |

---

## 10. Out of Scope (v1.0 Hackathon)

- ❌ Full Kafka/RabbitMQ integration (use direct HTTP for hackathon)
- ❌ Production Elasticsearch deployment
- ❌ PyTorch deep learning models (stick with Scikit-learn)
- ❌ Multi-hospital federation
- ❌ Mobile application
- ❌ SIEM integration
- ❌ Full PKI certificate management

---

## 11. Glossary

| Term                  | Definition                                                    |
|-----------------------|---------------------------------------------------------------|
| **TLS/SSL**           | Transport Layer Security — encrypts network traffic           |
| **Isolation Forest**  | ML algorithm for detecting outliers in high-dimensional data  |
| **HIPAA**             | Health Insurance Portability and Accountability Act           |
| **Edge Computing**    | Processing data near the source (hospital gateway)            |
| **Trust Score**       | AI-calculated confidence score for device/session safety      |
| **DICOM**             | Digital Imaging and Communications in Medicine protocol       |
| **iptables**          | Linux kernel firewall framework                               |
| **Anomaly Score**     | 0-100 scale indicating likelihood of malicious behavior       |

---

> **Document Status**: ✅ Final (Hackathon MVP Scope)  
> **Last Updated**: March 9, 2026

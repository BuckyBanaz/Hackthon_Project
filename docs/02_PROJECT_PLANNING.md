# 📐 Project Planning & Architecture
## MedShield Edge AI — System Design & Sprint Plan

---

## 1. Team Structure & Roles

### 🔒 Cybersecurity Lead (Cyber)
| Area                | Responsibility                                           |
|---------------------|----------------------------------------------------------|
| **Network Capture** | Packet sniffing with Scapy, traffic pattern extraction    |
| **Firewall**        | iptables rules, IP blocking, network security policies    |
| **Encryption**      | TLS/SSL analysis, OpenSSL key rotation setup              |
| **Security Testing**| Penetration testing, vulnerability simulation             |
| **Backend (Packet)**| `/packet` endpoint logic, suspicious traffic detection    |

### 💻 Full-Stack Developer (Dev)
| Area                | Responsibility                                           |
|---------------------|----------------------------------------------------------|
| **AI/ML Engine**    | Isolation Forest model, feature extraction, trust scores  |
| **Backend API**     | FastAPI endpoints, PostgreSQL, WebSocket (future)         |
| **Frontend**        | React dashboard (already built with Lovable)              |
| **Integration**     | Connect sniffer → backend → dashboard pipeline            |
| **DevOps**          | Docker setup, deployment configuration                   |

---

## 2. System Architecture (Detailed)

```
                    HOSPITAL NETWORK (Simulated)
                    ┌─────────────────────────┐
                    │  Medical Devices (IoT)   │
                    │  ┌─────┐ ┌─────┐ ┌─────┐│
                    │  │ CT  │ │ MRI │ │ Vent││
                    │  └──┬──┘ └──┬──┘ └──┬──┘│
                    │     └───────┼───────┘    │
                    │             │            │
                    └─────────────┼────────────┘
                                  │ Encrypted Traffic (TLS 1.3)
                                  ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      EDGE GATEWAY (Docker)                          │
│                                                                     │
│  ┌──────────────────────────────────────────────────────────────┐   │
│  │  LAYER 1: PACKET CAPTURE                     [🔒 Cyber]     │   │
│  │  ┌─────────────┐    ┌────────────────────┐                  │   │
│  │  │ Scapy       │───▶│ sniffer.py         │                  │   │
│  │  │ Sniffer     │    │ • Extract src_ip    │                  │   │
│  │  │ (Raw        │    │ • Extract dst_ip    │                  │   │
│  │  │  Packets)   │    │ • Extract pkt_len   │                  │   │
│  │  └─────────────┘    │ • Extract dst_port  │                  │   │
│  │                      │ • POST to /packet   │                  │   │
│  │                      └────────┬───────────┘                  │   │
│  └───────────────────────────────┼──────────────────────────────┘   │
│                                  │ HTTP POST (JSON)                 │
│  ┌───────────────────────────────▼──────────────────────────────┐   │
│  │  LAYER 2: FASTAPI BACKEND                  [🔒 Cyber + 💻 Dev]│   │
│  │  ┌─────────────────────────────────────────┐                │   │
│  │  │  FastAPI Server (port 8000)              │                │   │
│  │  │  ┌──────────────┐  ┌─────────────────┐  │                │   │
│  │  │  │ POST /packet │  │ GET /alerts     │  │                │   │
│  │  │  │ POST /block  │  │ GET /devices    │  │                │   │
│  │  │  │ GET /stats   │  │ GET /logs       │  │                │   │
│  │  │  └──────┬───────┘  └────────┬────────┘  │                │   │
│  │  │         │                   │            │                │   │
│  │  └─────────┼───────────────────┼────────────┘                │   │
│  └────────────┼───────────────────┼─────────────────────────────┘   │
│               │                   │                                 │
│  ┌────────────▼───────────────────┼─────────────────────────────┐   │
│  │  LAYER 3: AI ENGINE                          [💻 Dev]        │   │
│  │  ┌────────────────────┐  ┌─────────────────────────────┐    │   │
│  │  │ Feature Extraction │  │ Isolation Forest Model      │    │   │
│  │  │ • Packet size      │─▶│ • Anomaly score (0-100)     │    │   │
│  │  │ • Timing patterns  │  │ • Threshold check (≥65)     │    │   │
│  │  │ • Port frequency   │  │ • Auto-block trigger        │    │   │
│  │  │ • Protocol type    │  │ • Trust score update        │    │   │
│  │  └────────────────────┘  └──────────┬──────────────────┘    │   │
│  └──────────────────────────────────────┼───────────────────────┘   │
│                                         │                           │
│  ┌──────────────────────────────────────▼───────────────────────┐   │
│  │  LAYER 4: RESPONSE ENGINE              [🔒 Cyber + 💻 Dev]   │   │
│  │  ┌──────────────┐  ┌───────────────┐  ┌──────────────────┐  │   │
│  │  │ Auto-Block   │  │ Alert System  │  │ Trust Score      │  │   │
│  │  │ (iptables)   │  │ (DB + WebSoc) │  │ Engine           │  │   │
│  │  │ [🔒 Cyber]   │  │ [💻 Dev]      │  │ [💻 Dev]         │  │   │
│  │  └──────────────┘  └───────────────┘  └──────────────────┘  │   │
│  └──────────────────────────────────────────────────────────────┘   │
│                                                                     │
│  ┌──────────────────────────────────────────────────────────────┐   │
│  │  LAYER 5: DATA STORE                        [💻 Dev]        │   │
│  │  ┌──────────────┐  ┌───────────────┐  ┌──────────────────┐  │   │
│  │  │ PostgreSQL   │  │ blocked_ips   │  │ AI Model Store   │  │   │
│  │  │ (Metadata)   │  │ .json         │  │ (pickle/joblib)  │  │   │
│  │  └──────────────┘  └───────────────┘  └──────────────────┘  │   │
│  └──────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────┘
                                  │
                                  │ REST API
                                  ▼
┌─────────────────────────────────────────────────────────────────────┐
│  LAYER 6: SECURITY DASHBOARD (React)              [💻 Dev]         │
│  ┌───────────┐ ┌─────────┐ ┌────────┐ ┌──────┐ ┌────────────────┐ │
│  │ Dashboard │ │ Devices │ │ Alerts │ │ Logs │ │ Firewall Rules │ │
│  │ (Metrics  │ │ (Inven- │ │ (Feed  │ │(Stre-│ │ (Manage +      │ │
│  │  + Chart) │ │  tory)  │ │  +Sev) │ │ am)  │ │  AI Auto)      │ │
│  └───────────┘ └─────────┘ └────────┘ └──────┘ └────────────────┘ │
│                Built with: React + Vite + TypeScript + Tailwind    │
│                Component Library: shadcn/ui + Radix + Recharts     │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 3. Data Flow Pipeline

```
Step 1 [🔒 Cyber]    Step 2 [🔒 Cyber]     Step 3 [💻 Dev]
┌──────────┐        ┌──────────────┐       ┌─────────────────┐
│ Hospital │  raw   │ sniffer.py   │ JSON  │ FastAPI         │
│ Network  │──pkts─▶│ (Scapy)      │──────▶│ POST /packet    │
│ Traffic  │        │ Extract meta │       │ Validate data   │
└──────────┘        └──────────────┘       └────────┬────────┘
                                                     │
                          Step 4 [💻 Dev]             │
                    ┌─────────────────────┐          │
                    │  AI Anomaly Engine   │◀─────────┘
                    │  Isolation Forest    │
                    │  → anomaly_score     │
                    └────────┬────────────┘
                             │
              ┌──────────────┼──────────────┐
              ▼              ▼              ▼
    Step 5a [🔒 Cyber]  Step 5b [💻 Dev]   Step 5c [💻 Dev]
    ┌────────────┐    ┌──────────────┐   ┌──────────────┐
    │ score ≥ 65 │    │ Store in     │   │ Update Trust │
    │ → iptables │    │ PostgreSQL   │   │ Score Engine │
    │ AUTO-BLOCK │    │ Log alert    │   │ Per-device   │
    └────────────┘    └──────────────┘   └──────────────┘
              │              │              │
              └──────────────┼──────────────┘
                             ▼
                    Step 6 [💻 Dev]
                    ┌─────────────────┐
                    │ React Dashboard │
                    │ Live update via  │
                    │ polling / WS     │
                    └─────────────────┘
```

---

## 4. Sprint Plan (Hackathon — 3 Sprints)

### 🏃 Sprint 1: Foundation & Core Pipeline (Day 1 - First Half)
**Goal:** Get the basic packet capture → backend → detection pipeline working

| Task ID | Task                                 | Owner      | Hours | Status |
|---------|--------------------------------------|------------|-------|--------|
| S1-01   | Migrate `backend.py` from Flask → FastAPI | 🔒 Cyber   | 1h    | ⬜     |
| S1-02   | Enhance `sniffer.py` with more metadata | 🔒 Cyber   | 1.5h  | ⬜     |
| S1-03   | Build AI anomaly detection module    | 💻 Dev     | 2h    | ⬜     |
| S1-04   | Create feature extraction pipeline   | 💻 Dev     | 1.5h  | ⬜     |
| S1-05   | Set up PostgreSQL schema + models    | 💻 Dev     | 1h    | ⬜     |
| S1-06   | Test end-to-end: sniffer → API → AI | Both       | 0.5h  | ⬜     |

### 🏃 Sprint 2: Security Features & API (Day 1 - Second Half)
**Goal:** Add firewall auto-block, trust scoring, and full API layer

| Task ID | Task                                 | Owner      | Hours | Status |
|---------|--------------------------------------|------------|-------|--------|
| S2-01   | Implement iptables auto-block logic  | 🔒 Cyber   | 1.5h  | ⬜     |
| S2-02   | Build Trust Score Engine             | 💻 Dev     | 1.5h  | ⬜     |
| S2-03   | Create remaining API endpoints       | 💻 Dev     | 1.5h  | ⬜     |
| S2-04   | Add TLS pattern detection features   | 🔒 Cyber   | 1h    | ⬜     |
| S2-05   | Set up blocked IP management         | 🔒 Cyber   | 0.5h  | ⬜     |
| S2-06   | Connect frontend to live backend API | 💻 Dev     | 1h    | ⬜     |

### 🏃 Sprint 3: Integration, Dashboard & Demo Polish (Day 2)
**Goal:** Full integration, dashboard connected to live data, demo-ready

| Task ID | Task                                 | Owner      | Hours | Status |
|---------|--------------------------------------|------------|-------|--------|
| S3-01   | Docker containerization              | 💻 Dev     | 1.5h  | ⬜     |
| S3-02   | Dashboard API integration            | 💻 Dev     | 2h    | ⬜     |
| S3-03   | Network simulation setup             | 🔒 Cyber   | 1h    | ⬜     |
| S3-04   | End-to-end testing                   | Both       | 1h    | ⬜     |
| S3-05   | Demo script preparation              | Both       | 1h    | ⬜     |
| S3-06   | Presentation slides                  | Both       | 1h    | ⬜     |

---

## 5. API Endpoint Design (FastAPI)

### Base URL: `http://localhost:8000`

```
┌─────────────────────────────────────────────────────────────┐
│  MedShield Edge AI — FastAPI Endpoints                      │
│                                                             │
│  🔒 Cyber Lead Endpoints:                                   │
│  ├── POST /packet          → Receive captured packet data   │
│  ├── POST /block/{ip}      → Manually block an IP           │
│  └── DELETE /block/{ip}    → Unblock an IP                  │
│                                                             │
│  💻 Developer Endpoints:                                    │
│  ├── GET  /stats           → Dashboard statistics           │
│  ├── GET  /alerts          → Security alerts list           │
│  ├── GET  /devices         → Device inventory               │
│  ├── GET  /logs            → System event logs              │
│  ├── GET  /firewall/rules  → Get firewall rules             │
│  ├── POST /firewall/rules  → Add firewall rule              │
│  ├── PUT  /firewall/rules/{id} → Update rule                │
│  └── GET  /trust-scores    → Device trust scores            │
│                                                             │
│  🔒+💻 Shared Endpoints:                                    │
│  ├── GET  /health          → System health check            │
│  └── WS  /ws/traffic       → Real-time traffic stream (P2)  │
└─────────────────────────────────────────────────────────────┘
```

### Key API Schemas

```python
# POST /packet — Request Body
{
    "src_ip": "192.168.1.10",
    "dst_ip": "192.168.1.100",
    "dst_port": 443,
    "packet_length": 1500,
    "protocol": "TCP",
    "timestamp": "2026-03-09T14:32:07.234Z"
}

# POST /packet — Response
{
    "status": "suspicious" | "normal",
    "anomaly_score": 78.5,
    "action": "block_ip" | "monitor" | "allow",
    "trust_score": 0.34,
    "device_id": "MED-CT-01"
}

# GET /stats — Response
{
    "devices_monitored": 1284,
    "packets_analyzed": 45230,
    "threats_blocked": 23,
    "high_risk_devices": 3,
    "anomaly_avg": 42.1
}

# GET /alerts — Response
{
    "alerts": [
        {
            "id": 1,
            "severity": "critical",
            "message": "Unauthorized TLS handshake from 192.168.4.107",
            "source": "Firewall",
            "timestamp": "2026-03-09T14:32:07Z",
            "acknowledged": false
        }
    ]
}
```

---

## 6. Database Schema (PostgreSQL)

```sql
-- Packet logs table
CREATE TABLE packet_logs (
    id              SERIAL PRIMARY KEY,
    src_ip          VARCHAR(45) NOT NULL,
    dst_ip          VARCHAR(45) NOT NULL,
    dst_port        INTEGER,
    packet_length   INTEGER,
    protocol        VARCHAR(10),
    anomaly_score   FLOAT,
    action_taken    VARCHAR(20), -- 'allow', 'monitor', 'block'
    created_at      TIMESTAMP DEFAULT NOW()
);

-- Device inventory
CREATE TABLE devices (
    id              VARCHAR(20) PRIMARY KEY,
    name            VARCHAR(100),
    type            VARCHAR(50),
    ip_address      VARCHAR(45),
    status          VARCHAR(10) DEFAULT 'online',
    risk_level      VARCHAR(15) DEFAULT 'safe',
    trust_score     FLOAT DEFAULT 1.0,
    last_seen       TIMESTAMP DEFAULT NOW()
);

-- Security alerts
CREATE TABLE alerts (
    id              SERIAL PRIMARY KEY,
    severity        VARCHAR(10) NOT NULL, -- critical, high, medium, low
    message         TEXT,
    source          VARCHAR(50),
    acknowledged    BOOLEAN DEFAULT FALSE,
    created_at      TIMESTAMP DEFAULT NOW()
);

-- Firewall rules
CREATE TABLE firewall_rules (
    id              SERIAL PRIMARY KEY,
    name            VARCHAR(100),
    source_ip       VARCHAR(50),
    destination_ip  VARCHAR(50),
    port            VARCHAR(10),
    protocol        VARCHAR(10),
    action          VARCHAR(10), -- allow, block
    enabled         BOOLEAN DEFAULT TRUE,
    ai_generated    BOOLEAN DEFAULT FALSE,
    hits            INTEGER DEFAULT 0,
    created_at      TIMESTAMP DEFAULT NOW()
);

-- Blocked IPs
CREATE TABLE blocked_ips (
    id              SERIAL PRIMARY KEY,
    ip_address      VARCHAR(45) NOT NULL,
    reason          TEXT,
    blocked_by      VARCHAR(20), -- 'ai', 'manual'
    blocked_at      TIMESTAMP DEFAULT NOW()
);
```

---

## 7. Directory Structure (Target)

```
hackthon/
├── docs/                           # 📄 Documentation (you are here)
│   ├── 01_PRD.md
│   ├── 02_PROJECT_PLANNING.md
│   ├── 03_SPRINT_TASKS.md
│   └── 04_INTEGRATION_GUIDE.md
│
├── network_monitor_project/       # 🔒 Cybersecurity module
│   ├── sniffer.py                  # Packet capture (Scapy)
│   ├── backend.py                  # FastAPI backend (migrate from Flask)
│   ├── firewall.py                 # iptables auto-block logic
│   ├── blocked_ips.json            # Blocked IP list
│   ├── requirements.txt            # Python dependencies
│   └── Dockerfile                  # Container config
│
├── ai_engine/                     # 💻 AI/ML module (to create)
│   ├── model.py                    # Isolation Forest model
│   ├── feature_extractor.py        # Feature extraction pipeline
│   ├── trust_score.py              # Trust Score Engine
│   ├── train.py                    # Model training script
│   └── requirements.txt            # ML dependencies
│
├── medshield-edge-ai/             # 💻 Frontend (React dashboard)
│   ├── src/
│   │   ├── pages/                  # Dashboard, Devices, Alerts, etc.
│   │   ├── components/
│   │   │   ├── dashboard/          # MetricCards, TrafficChart, etc.
│   │   │   └── ui/                 # shadcn/ui components
│   │   ├── lib/                    # Utilities, mock data, API client
│   │   └── hooks/                  # Custom React hooks
│   ├── package.json
│   └── Dockerfile
│
├── docker-compose.yml             # Orchestration
├── .env                            # Environment variables
└── README.md                       # Project overview
```

---

## 8. Communication & Handoff Points

### Where Cyber and Dev code meets:

| Integration Point   | Cyber Provides                     | Dev Provides                       |
|---------------------|------------------------------------|------------------------------------|
| **Packet Endpoint** | `sniffer.py` sends JSON POST       | FastAPI `/packet` receives & processes |
| **AI Input**        | Feature metadata (size, timing)    | Isolation Forest model consumes     |
| **Auto-Block**      | `firewall.py` executes iptables    | AI engine triggers block decision   |
| **Dashboard Data**  | Network simulation traffic         | API endpoints serve to React        |
| **Blocked IPs**     | `blocked_ips.json` maintained      | Read by API, displayed in UI        |

### Data Contract (JSON format both sides must follow):
```json
{
    "src_ip": "string (IPv4)",
    "dst_ip": "string (IPv4)", 
    "dst_port": "integer",
    "packet_length": "integer (bytes)",
    "protocol": "string (TCP/UDP/ICMP)",
    "timestamp": "string (ISO 8601)"
}
```

---

> **Document Status**: ✅ Final  
> **Last Updated**: March 9, 2026

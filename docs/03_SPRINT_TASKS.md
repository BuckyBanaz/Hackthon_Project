# 📋 Sprint Tasks — Detailed Breakdown
## MedShield Edge AI — Role-Based Task Board

---

## 🏷️ Legends

### Role Tags
| Tag          | Role                    | Person       |
|--------------|-------------------------|--------------|
| 🔒 `CYBER`  | Cybersecurity Lead      | Cyber Team   |
| 💻 `DEV`    | Full-Stack Developer    | Dev Team     |
| 🤝 `BOTH`   | Collaborative Task      | Both         |

### Priority Tags
| Tag  | Meaning                                  |
|------|------------------------------------------|
| 🔴 P0 | **Must Have** — System won't work without it |
| 🟠 P1 | **Should Have** — Important for demo        |
| 🟡 P2 | **Nice to Have** — If time permits          |

### Status Tags
| Tag | Meaning       |
|-----|---------------|
| ⬜  | To Do         |
| 🔄  | In Progress   |
| ✅  | Done          |
| ❌  | Blocked       |

### Complexity Tags
| Tag | Meaning           |
|-----|-------------------|
| 🟢  | Easy (< 1 hour)  |
| 🟡  | Medium (1-2 hrs)  |
| 🔴  | Hard (2+ hours)   |

---

## 🏃 Sprint 1: Foundation & Core Pipeline
> **Duration:** Day 1, First Half (~4-5 hours)  
> **Goal:** Sniffer → FastAPI Backend → AI Detection pipeline working end-to-end

---

### 🔒 CYBER Tasks — Sprint 1

#### TASK C1-01: Migrate backend.py from Flask to FastAPI
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | C1-01                                                        |
| **Role**     | 🔒 CYBER                                                     |
| **Priority** | 🔴 P0                                                        |
| **Complexity** | 🟡 Medium                                                  |
| **Est. Time** | 1 hour                                                      |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | None                                                       |

**Description:**  
Migrate the existing Flask-based `backend.py` to FastAPI. The current code uses Flask for receiving packet data — convert to FastAPI with Pydantic models for request validation.

**Acceptance Criteria:**
- [ ] FastAPI server running on port 8000
- [ ] `POST /packet` endpoint working with Pydantic model validation
- [ ] Returns JSON response with status (normal/suspicious)
- [ ] Packet length > 1000 bytes triggers "suspicious" flag
- [ ] Blocked IPs saved to `blocked_ips.json`
- [ ] CORS enabled for frontend access

**Current Code (Flask):**
```python
# backend.py — CURRENT (Flask)
from flask import Flask, request, jsonify
app = Flask(__name__)
app.run(host="0.0.0.0", port=8000)
```

**Target Code (FastAPI):**
```python
# backend.py — TARGET (FastAPI)
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="MedShield Edge AI")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class PacketData(BaseModel):
    src_ip: str
    dst_ip: str
    dst_port: int = 80
    packet_length: int
    protocol: str = "TCP"

@app.post("/packet")
async def receive_packet(data: PacketData):
    # ... detection logic
    pass

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

---

#### TASK C1-02: Enhance sniffer.py with Extended Metadata
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | C1-02                                                        |
| **Role**     | 🔒 CYBER                                                     |
| **Priority** | 🔴 P0                                                        |
| **Complexity** | 🟡 Medium                                                  |
| **Est. Time** | 1.5 hours                                                   |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | C1-01 (FastAPI must be running)                             |

**Description:**  
Enhance the packet sniffer to extract richer metadata for AI processing. Currently only captures src_ip, dst_ip, packet_length, and hardcoded dst_port.

**Acceptance Criteria:**
- [ ] Extract actual `dst_port` from TCP/UDP headers
- [ ] Extract `protocol` type (TCP, UDP, ICMP)
- [ ] Add `timestamp` to each packet
- [ ] Add `packet_count` (running counter per src_ip)
- [ ] Add error handling for backend connection failures
- [ ] Configurable backend URL
- [ ] Add TLS detection (port 443, 8443)
- [ ] Handle packet capture rate > 100 pkt/sec

**New Fields to Extract:**
```python
data = {
    "src_ip": src_ip,
    "dst_ip": dst_ip,
    "dst_port": actual_port,         # NEW: real port
    "packet_length": length,
    "protocol": protocol_type,       # NEW: TCP/UDP/ICMP
    "timestamp": datetime.now().isoformat(),  # NEW
    "is_tls": bool(port in [443, 8443]),      # NEW
}
```

---

#### TASK C1-03: Set Up Network Simulation Environment
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | C1-03                                                        |
| **Role**     | 🔒 CYBER                                                     |
| **Priority** | 🟠 P1                                                        |
| **Complexity** | 🟢 Easy                                                    |
| **Est. Time** | 0.5 hours                                                   |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | None                                                       |

**Description:**  
Set up a simulated hospital network environment for demo purposes. Create script to generate realistic medical device traffic patterns.

**Acceptance Criteria:**
- [ ] Script that generates simulated traffic
- [ ] Mix of normal and suspicious traffic patterns
- [ ] Device IPs map to medical device types
- [ ] Can run independently for demo

---

### 💻 DEV Tasks — Sprint 1

#### TASK D1-01: Build AI Anomaly Detection Module
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | D1-01                                                        |
| **Role**     | 💻 DEV                                                       |
| **Priority** | 🔴 P0                                                        |
| **Complexity** | 🔴 Hard                                                    |
| **Est. Time** | 2 hours                                                     |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | None                                                       |

**Description:**  
Build the core AI anomaly detection engine using Scikit-learn's Isolation Forest. Must process packet metadata and return anomaly scores.

**Acceptance Criteria:**
- [ ] Isolation Forest model created with proper hyperparameters
- [ ] Feature extraction pipeline: packet_length, dst_port, protocol encoding
- [ ] Anomaly score output on 0-100 scale
- [ ] Threshold detection (configurable, default 65)
- [ ] Model saves to file (pickle/joblib)
- [ ] Pre-trained on synthetic hospital traffic data
- [ ] Can process individual packets in < 10ms

**File:** `ai_engine/model.py`
```python
from sklearn.ensemble import IsolationForest
import numpy as np
import joblib

class AnomalyDetector:
    def __init__(self, contamination=0.1, threshold=65):
        self.model = IsolationForest(
            n_estimators=100,
            contamination=contamination,
            random_state=42
        )
        self.threshold = threshold
        
    def train(self, features: np.ndarray):
        """Train on normal traffic patterns"""
        self.model.fit(features)
        
    def predict(self, features: np.ndarray) -> dict:
        """Returns anomaly score and action"""
        raw_score = self.model.decision_function(features)
        anomaly_score = self._normalize_score(raw_score[0])
        
        action = "block_ip" if anomaly_score >= self.threshold else \
                 "monitor" if anomaly_score >= 40 else "allow"
        
        return {
            "anomaly_score": round(anomaly_score, 1),
            "is_anomaly": anomaly_score >= self.threshold,
            "action": action
        }
    
    def _normalize_score(self, raw_score: float) -> float:
        """Convert raw IsolationForest score to 0-100 scale"""
        return max(0, min(100, (1 - raw_score) * 50 + 50))
    
    def save(self, path: str):
        joblib.dump(self.model, path)
    
    def load(self, path: str):
        self.model = joblib.load(path)
```

---

#### TASK D1-02: Create Feature Extraction Pipeline
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | D1-02                                                        |
| **Role**     | 💻 DEV                                                       |
| **Priority** | 🔴 P0                                                        |
| **Complexity** | 🟡 Medium                                                  |
| **Est. Time** | 1.5 hours                                                   |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | D1-01                                                      |

**Description:**  
Build the feature extraction layer that converts raw packet metadata into ML-ready features.

**Acceptance Criteria:**
- [ ] Convert packet JSON to feature vector
- [ ] Encode categorical features (protocol → numeric)
- [ ] Normalize numeric features (packet_length, port)
- [ ] Add derived features (is_tls, is_common_port, etc.)
- [ ] Handle missing/invalid data gracefully

**File:** `ai_engine/feature_extractor.py`
```python
import numpy as np

class FeatureExtractor:
    PROTOCOL_MAP = {"TCP": 0, "UDP": 1, "ICMP": 2}
    COMMON_PORTS = {22, 53, 80, 443, 104, 8080, 8443}
    
    def extract(self, packet_data: dict) -> np.ndarray:
        features = [
            packet_data.get("packet_length", 0),
            packet_data.get("dst_port", 0),
            self.PROTOCOL_MAP.get(packet_data.get("protocol", "TCP"), 3),
            1 if packet_data.get("dst_port", 0) in [443, 8443] else 0,
            1 if packet_data.get("dst_port", 0) in self.COMMON_PORTS else 0,
            packet_data.get("packet_length", 0) / 1500,  # normalized
        ]
        return np.array(features).reshape(1, -1)
```

---

#### TASK D1-03: Set Up PostgreSQL Schema & Database Models
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | D1-03                                                        |
| **Role**     | 💻 DEV                                                       |
| **Priority** | 🟠 P1                                                        |
| **Complexity** | 🟡 Medium                                                  |
| **Est. Time** | 1 hour                                                      |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | None                                                       |

**Description:**  
Set up PostgreSQL database with proper schema for packet logs, alerts, devices, and firewall rules. Use SQLAlchemy with FastAPI.

**Acceptance Criteria:**
- [ ] Docker PostgreSQL container running
- [ ] SQLAlchemy models created for all tables
- [ ] Database migration script
- [ ] Connection pooling configured
- [ ] Seed data for device inventory

---

### 🤝 JOINT Tasks — Sprint 1

#### TASK J1-01: End-to-End Pipeline Test
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | J1-01                                                        |
| **Role**     | 🤝 BOTH                                                      |
| **Priority** | 🔴 P0                                                        |
| **Complexity** | 🟢 Easy                                                    |
| **Est. Time** | 30 minutes                                                  |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | C1-01, C1-02, D1-01, D1-02                                |

**Description:**  
Test the complete pipeline: Sniffer captures packets → sends to FastAPI → AI engine processes → returns anomaly score → blocks if needed.

**Acceptance Criteria:**
- [ ] Sniffer captures real/simulated traffic
- [ ] FastAPI receives and validates packet data
- [ ] AI engine returns anomaly scores
- [ ] Suspicious packets trigger block action
- [ ] Logs are generated for the entire flow

---

## 🏃 Sprint 2: Security Features & API Layer
> **Duration:** Day 1, Second Half (~4-5 hours)  
> **Goal:** Auto-blocking, trust scoring, full API, frontend connection

---

### 🔒 CYBER Tasks — Sprint 2

#### TASK C2-01: Implement iptables Auto-Block System
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | C2-01                                                        |
| **Role**     | 🔒 CYBER                                                     |
| **Priority** | 🔴 P0                                                        |
| **Complexity** | 🟡 Medium                                                  |
| **Est. Time** | 1.5 hours                                                   |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | C1-01                                                      |

**Description:**  
Create a firewall module that automatically blocks suspicious IPs using iptables commands based on AI decisions.

**Acceptance Criteria:**
- [ ] `firewall.py` module with block/unblock functions
- [ ] Executes iptables commands to block IPs
- [ ] Logs all firewall actions
- [ ] Maintains blocklist in both JSON and DB
- [ ] Can be called from FastAPI endpoint
- [ ] Supports manual block/unblock via API

**File:** `network_monitor_project/firewall.py`
```python
import subprocess
import json
from datetime import datetime

class FirewallManager:
    def __init__(self, blocklist_path="blocked_ips.json"):
        self.blocklist_path = blocklist_path
        self.blocked_ips = self._load_blocklist()
    
    def block_ip(self, ip: str, reason: str = "AI Auto-Block") -> dict:
        """Block an IP using iptables"""
        try:
            subprocess.run(
                ["iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"],
                check=True, capture_output=True
            )
            record = {
                "ip": ip,
                "reason": reason,
                "blocked_at": datetime.now().isoformat()
            }
            self.blocked_ips.append(record)
            self._save_blocklist()
            return {"status": "blocked", "ip": ip}
        except subprocess.CalledProcessError as e:
            return {"status": "error", "message": str(e)}
    
    def unblock_ip(self, ip: str) -> dict:
        """Unblock a previously blocked IP"""
        try:
            subprocess.run(
                ["iptables", "-D", "INPUT", "-s", ip, "-j", "DROP"],
                check=True, capture_output=True
            )
            self.blocked_ips = [b for b in self.blocked_ips if b["ip"] != ip]
            self._save_blocklist()
            return {"status": "unblocked", "ip": ip}
        except subprocess.CalledProcessError as e:
            return {"status": "error", "message": str(e)}
```

---

#### TASK C2-02: Add TLS/SSL Pattern Detection
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | C2-02                                                        |
| **Role**     | 🔒 CYBER                                                     |
| **Priority** | 🟠 P1                                                        |
| **Complexity** | 🟡 Medium                                                  |
| **Est. Time** | 1 hour                                                      |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | C1-02                                                      |

**Description:**  
Enhance sniffer to detect TLS handshake patterns, certificate anomalies, and cipher suite mismatches without decrypting traffic.

**Acceptance Criteria:**
- [ ] Detect TLS ClientHello / ServerHello patterns
- [ ] Flag unknown/suspicious cipher suites
- [ ] Detect certificate size anomalies
- [ ] Send TLS metadata to backend for AI analysis

---

#### TASK C2-03: OpenSSL Key Rotation Setup
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | C2-03                                                        |
| **Role**     | 🔒 CYBER                                                     |
| **Priority** | 🟡 P2                                                        |
| **Complexity** | 🟢 Easy                                                    |
| **Est. Time** | 0.5 hours                                                   |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | None                                                       |

**Description:**  
Create a script for automated key rotation using OpenSSL for the internal communication encryption.

---

### 💻 DEV Tasks — Sprint 2

#### TASK D2-01: Build Trust Score Engine
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | D2-01                                                        |
| **Role**     | 💻 DEV                                                       |
| **Priority** | 🟠 P1                                                        |
| **Complexity** | 🟡 Medium                                                  |
| **Est. Time** | 1.5 hours                                                   |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | D1-01                                                      |

**Description:**  
Create an engine that calculates trust scores for each device/session based on historical behavior and current anomaly scores.

**Acceptance Criteria:**
- [ ] Trust score range: 0.0 (untrusted) to 1.0 (fully trusted)
- [ ] Factors: anomaly history, packet frequency, time patterns
- [ ] Decays over time for inactive devices
- [ ] Updates in real-time with each packet
- [ ] Stored per-device in database

**File:** `ai_engine/trust_score.py`
```python
class TrustScoreEngine:
    def __init__(self, decay_rate=0.01):
        self.scores = {}  # ip -> trust_score
        self.decay_rate = decay_rate
    
    def update_score(self, ip: str, anomaly_score: float) -> float:
        """Update trust score based on latest anomaly detection"""
        current = self.scores.get(ip, 0.8)  # default trust
        
        if anomaly_score >= 65:
            # High anomaly → reduce trust significantly
            penalty = (anomaly_score - 65) / 100
            current = max(0.0, current - penalty)
        else:
            # Normal behavior → slowly rebuild trust
            current = min(1.0, current + 0.01)
        
        self.scores[ip] = round(current, 3)
        return self.scores[ip]
    
    def get_risk_level(self, ip: str) -> str:
        score = self.scores.get(ip, 0.8)
        if score < 0.3: return "high"
        if score < 0.6: return "suspicious"
        return "safe"
```

---

#### TASK D2-02: Create Full API Endpoint Layer
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | D2-02                                                        |
| **Role**     | 💻 DEV                                                       |
| **Priority** | 🟠 P1                                                        |
| **Complexity** | 🟡 Medium                                                  |
| **Est. Time** | 1.5 hours                                                   |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | C1-01, D1-03                                               |

**Description:**  
Build all remaining FastAPI endpoints needed by the frontend dashboard.

**Acceptance Criteria:**
- [ ] `GET /stats` — returns dashboard metrics
- [ ] `GET /alerts` — returns security alerts, filterable by severity
- [ ] `GET /devices` — returns device inventory with risk levels
- [ ] `GET /logs` — returns system logs, filterable
- [ ] `GET /firewall/rules` — returns firewall rules
- [ ] `POST /firewall/rules` — add new rule
- [ ] `PUT /firewall/rules/{id}` — toggle rule enable/disable
- [ ] `GET /trust-scores` — returns per-device trust scores
- [ ] All endpoints return proper Pydantic response models
- [ ] Error handling with proper HTTP status codes

---

#### TASK D2-03: Connect Frontend to Live Backend API
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | D2-03                                                        |
| **Role**     | 💻 DEV                                                       |
| **Priority** | 🟠 P1                                                        |
| **Complexity** | 🟡 Medium                                                  |
| **Est. Time** | 1 hour                                                      |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | D2-02 (API endpoints must be ready)                        |

**Description:**  
Replace all mock/hardcoded data in the React frontend with live API calls to the FastAPI backend.

**Acceptance Criteria:**
- [ ] Create API client service (`src/lib/api.ts`)
- [ ] Replace `mockData.ts` usage with React Query API calls
- [ ] Dashboard metrics fetch from `/stats`
- [ ] Traffic chart polls from `/stats` or WebSocket
- [ ] Alerts page fetches from `/alerts`
- [ ] Devices page fetches from `/devices`
- [ ] Firewall page fetches/updates from `/firewall/rules`
- [ ] Logs page fetches from `/logs`
- [ ] Error states and loading states handled in UI

**Key Files to Modify:**
```
src/lib/api.ts               ← NEW: API client
src/lib/mockData.ts           ← MODIFY: fallback only
src/pages/Index.tsx            ← MODIFY: use API
src/pages/Alerts.tsx           ← MODIFY: use API
src/pages/Devices.tsx          ← MODIFY: use API
src/pages/Firewall.tsx         ← MODIFY: use API
src/pages/Logs.tsx             ← MODIFY: use API
src/components/dashboard/*     ← MODIFY: use API data
```

---

## 🏃 Sprint 3: Integration, Docker & Demo
> **Duration:** Day 2 (~5-6 hours)  
> **Goal:** Everything working together, containerized, demo-ready

---

### 🔒 CYBER Tasks — Sprint 3

#### TASK C3-01: Hospital Network Simulation Script
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | C3-01                                                        |
| **Role**     | 🔒 CYBER                                                     |
| **Priority** | 🔴 P0                                                        |
| **Complexity** | 🟡 Medium                                                  |
| **Est. Time** | 1 hour                                                      |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | C1-01, C1-02                                               |

**Description:**  
Create a traffic simulation script that generates realistic hospital network traffic for demo purposes. Mix of normal medical device traffic and attack patterns.

**Acceptance Criteria:**
- [ ] Generates traffic from diverse medical device IPs
- [ ] Simulates normal CT/MRI DICOM traffic
- [ ] Simulates attack patterns (brute force, exfiltration, port scanning)
- [ ] Configurable attack frequency
- [ ] Sends traffic to FastAPI backend
- [ ] Can run for 5-10 minutes for demo

**File:** `network_monitor_project/simulator.py`

---

#### TASK C3-02: Security Hardening Check
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | C3-02                                                        |
| **Role**     | 🔒 CYBER                                                     |
| **Priority** | 🟡 P2                                                        |
| **Complexity** | 🟢 Easy                                                    |
| **Est. Time** | 0.5 hours                                                   |
| **Status**   | ⬜ To Do                                                     |

**Description:**  
Review all code for security issues — no hardcoded secrets, proper input validation, no SQL injection risks.

---

### 💻 DEV Tasks — Sprint 3

#### TASK D3-01: Docker Compose Setup
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | D3-01                                                        |
| **Role**     | 💻 DEV                                                       |
| **Priority** | 🟠 P1                                                        |
| **Complexity** | 🟡 Medium                                                  |
| **Est. Time** | 1.5 hours                                                   |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | All Sprint 1 & Sprint 2 tasks                              |

**Description:**  
Containerize all services with Docker Compose for easy deployment and demo.

**Acceptance Criteria:**
- [ ] Dockerfile for backend (FastAPI + AI engine)
- [ ] Dockerfile for frontend (React build + nginx)
- [ ] Docker Compose with PostgreSQL, Backend, Frontend
- [ ] Network configuration between containers
- [ ] Environment variables for configuration
- [ ] Single `docker-compose up` starts everything
- [ ] Health checks for all services

**File:** `docker-compose.yml`
```yaml
version: '3.8'
services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: medshield
      POSTGRES_USER: medshield
      POSTGRES_PASSWORD: secure_password
    ports:
      - "5432:5432"
    volumes:
      - pgdata:/var/lib/postgresql/data

  backend:
    build: ./network_monitor_project
    ports:
      - "8000:8000"
    depends_on:
      - db
    environment:
      DATABASE_URL: postgresql://medshield:secure_password@db:5432/medshield

  frontend:
    build: ./medshield-edge-ai
    ports:
      - "3000:80"
    depends_on:
      - backend

volumes:
  pgdata:
```

---

#### TASK D3-02: Full Dashboard API Integration
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | D3-02                                                        |
| **Role**     | 💻 DEV                                                       |
| **Priority** | 🔴 P0                                                        |
| **Complexity** | 🔴 Hard                                                    |
| **Est. Time** | 2 hours                                                     |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | D2-02, D2-03                                               |

**Description:**  
Complete the dashboard integration so all pages show live data from the backend. Add real-time updates.

**Acceptance Criteria:**
- [ ] MetricCards show live stats from `/stats`
- [ ] TrafficChart updates with real anomaly scores
- [ ] SuspiciousIPTable shows actual blocked IPs
- [ ] AlertsTimeline shows real alerts from DB
- [ ] NetworkHeatmap reflects actual traffic patterns
- [ ] All pages have loading states and error handling
- [ ] Auto-refresh interval (3-5 seconds for dashboard)

---

### 🤝 JOINT Tasks — Sprint 3

#### TASK J3-01: End-to-End Integration Test
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | J3-01                                                        |
| **Role**     | 🤝 BOTH                                                      |
| **Priority** | 🔴 P0                                                        |
| **Complexity** | 🟡 Medium                                                  |
| **Est. Time** | 1 hour                                                      |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | All Sprint 2 tasks                                         |

**Description:**  
Full integration test of the complete pipeline: Simulated traffic → Sniffer → Backend → AI detection → Auto-block → Dashboard update.

**Test Scenarios:**
- [ ] Normal CT scanner traffic → should pass through (trust score high)
- [ ] Brute force SSH attempt → should trigger alert + auto-block
- [ ] Data exfiltration pattern → should trigger critical alert
- [ ] Device goes offline → should update device inventory
- [ ] Blocked IP → should appear in firewall rules as "AI Auto-Block"
- [ ] Dashboard should update in real-time during tests

---

#### TASK J3-02: Demo Script & Presentation
| Field        | Value                                                        |
|--------------|--------------------------------------------------------------|
| **ID**       | J3-02                                                        |
| **Role**     | 🤝 BOTH                                                      |
| **Priority** | 🔴 P0                                                        |
| **Complexity** | 🟡 Medium                                                  |
| **Est. Time** | 1.5 hours                                                   |
| **Status**   | ⬜ To Do                                                     |
| **Depends On** | J3-01                                                      |

**Description:**  
Prepare the demo script, presentation slides, and rehearse the hackathon presentation.

**Demo Flow:**
1. Show the problem — hospitals can't decrypt traffic for security
2. Show MedShield Edge AI architecture diagram
3. Live demo: start traffic simulation
4. Show dashboard updating in real-time
5. Trigger an attack → show AI detecting it
6. Show auto-block in action on firewall page
7. Show device trust scores changing
8. Explain the tech stack and privacy-preserving approach

**Presentation Sections:**
- [ ] Problem Statement (1 slide)
- [ ] Solution Overview (1 slide)
- [ ] Architecture Diagram (1 slide)
- [ ] Live Demo (2-3 minutes)
- [ ] Tech Stack (1 slide)
- [ ] Privacy & HIPAA Compliance (1 slide)
- [ ] Future Scope (1 slide)

---

## 📊 Task Summary by Role

### 🔒 Cybersecurity Lead — All Tasks
| ID     | Task                               | Sprint | Priority | Est. | Depends On |
|--------|-------------------------------------|--------|----------|------|------------|
| C1-01  | Migrate Flask → FastAPI             | S1     | 🔴 P0    | 1h   | None       |
| C1-02  | Enhance sniffer.py metadata         | S1     | 🔴 P0    | 1.5h | C1-01      |
| C1-03  | Network simulation env              | S1     | 🟠 P1    | 0.5h | None       |
| C2-01  | iptables auto-block system          | S2     | 🔴 P0    | 1.5h | C1-01      |
| C2-02  | TLS/SSL pattern detection           | S2     | 🟠 P1    | 1h   | C1-02      |
| C2-03  | OpenSSL key rotation                | S2     | 🟡 P2    | 0.5h | None       |
| C3-01  | Hospital traffic simulator          | S3     | 🔴 P0    | 1h   | C1-01/02   |
| C3-02  | Security hardening check            | S3     | 🟡 P2    | 0.5h | None       |
|        |                                     |        | **Total**| **7.5h** |        |

### 💻 Developer — All Tasks
| ID     | Task                               | Sprint | Priority | Est. | Depends On |
|--------|-------------------------------------|--------|----------|------|------------|
| D1-01  | AI anomaly detection module         | S1     | 🔴 P0    | 2h   | None       |
| D1-02  | Feature extraction pipeline         | S1     | 🔴 P0    | 1.5h | D1-01      |
| D1-03  | PostgreSQL schema + models          | S1     | 🟠 P1    | 1h   | None       |
| D2-01  | Trust Score Engine                  | S2     | 🟠 P1    | 1.5h | D1-01      |
| D2-02  | Full API endpoint layer             | S2     | 🟠 P1    | 1.5h | C1-01,D1-03|
| D2-03  | Connect frontend to API             | S2     | 🟠 P1    | 1h   | D2-02      |
| D3-01  | Docker Compose setup                | S3     | 🟠 P1    | 1.5h | All S1+S2  |
| D3-02  | Full dashboard API integration      | S3     | 🔴 P0    | 2h   | D2-02/03   |
|        |                                     |        | **Total**| **12h** |        |

### 🤝 Joint Tasks
| ID     | Task                               | Sprint | Priority | Est. | Depends On     |
|--------|-------------------------------------|--------|----------|------|----------------|
| J1-01  | E2E pipeline test                   | S1     | 🔴 P0    | 0.5h | C1/D1 tasks    |
| J3-01  | Full integration test               | S3     | 🔴 P0    | 1h   | All S2 tasks   |
| J3-02  | Demo script & presentation          | S3     | 🔴 P0    | 1.5h | J3-01          |
|        |                                     |        | **Total**| **3h** |             |

---

## ⚡ Quick Start — What to Do RIGHT NOW

### 🔒 Cyber Lead — Start with:
1. **C1-01**: Open `network_monitor_project/backend.py` → rewrite with FastAPI
2. **C1-02**: Open `network_monitor_project/sniffer.py` → add more metadata

### 💻 Developer — Start with:
1. **D1-01**: Create `ai_engine/model.py` → Isolation Forest implementation
2. **D1-03**: Create PostgreSQL schema (can be done in parallel)

### First Integration Point:
> Once C1-01 and D1-01 are done → Run **J1-01** together to verify the pipeline works.

---

> **Document Status**: ✅ Final  
> **Last Updated**: March 9, 2026

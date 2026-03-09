# 🔌 Technical Integration Guide
## MedShield Edge AI — How Cyber + Dev Code Connects

---

## 1. Current State Assessment

### What Exists Right Now

| Component                  | Status      | Location                               | Notes                                    |
|---------------------------|-------------|----------------------------------------|------------------------------------------|
| **Packet Sniffer**        | ✅ Basic    | `network_monitor_project/sniffer.py`   | Works, needs more metadata extraction    |
| **Backend API**           | ✅ Basic    | `network_monitor_project/backend.py`   | Flask → needs migration to FastAPI       |
| **Blocked IPs Storage**   | ✅ Working  | `network_monitor_project/blocked_ips.json` | Simple JSON file                     |
| **React Dashboard**       | ✅ Complete | `medshield-edge-ai/`                   | Lovable-built, uses mock data           |
| **AI Engine**             | ❌ Missing  | `ai_engine/` (to create)              | Core ML module needed                    |
| **Trust Score Engine**    | ❌ Missing  | `ai_engine/trust_score.py`            | Needs implementation                     |
| **Firewall Manager**     | ❌ Missing  | `network_monitor_project/firewall.py` | iptables integration needed              |
| **PostgreSQL**            | ❌ Missing  | Docker container                       | Schema designed, needs setup             |
| **Docker Setup**          | ❌ Missing  | `docker-compose.yml`                   | Containerization needed                  |

### What the Frontend Already Has (from Lovable)

The React dashboard is **already built** with these pages:

| Page          | Route          | Components Used                                    | Data Source     |
|---------------|----------------|-----------------------------------------------------|-----------------|
| Dashboard     | `/`            | MetricCards, TrafficChart, SuspiciousIPTable, NetworkHeatmap, AlertsTimeline | `mockData.ts` |
| Devices       | `/devices`     | Device table with risk badges, search, status       | Hardcoded array |
| Alerts        | `/alerts`      | Severity filter, alert feed, acknowledge            | Hardcoded array |
| Firewall      | `/firewall`    | Rule table, toggle switches, AI Auto-Block badges   | Hardcoded array |
| Logs          | `/logs`        | Event stream, level badges, search filter           | Hardcoded array |
| Architecture  | `/architecture`| SVG system diagram                                  | Static SVG      |
| Settings      | `/settings`    | AI config, notifications, storage settings          | Static form     |

**Key insight:** The frontend is pretty complete — the main work is replacing hardcoded/mock data with live API calls.

---

## 2. Integration Architecture

### How Everything Connects

```
┌────────────────────────────────────────────────────────────────────┐
│                        INTEGRATION MAP                             │
│                                                                    │
│  🔒 CYBER CODE                    💻 DEV CODE                     │
│  ─────────────                    ──────────                       │
│                                                                    │
│  sniffer.py ──── HTTP POST ────▶ backend.py (FastAPI)             │
│       │                              │                             │
│       │                              ├──▶ ai_engine/model.py      │
│       │                              ├──▶ ai_engine/trust_score.py│
│       │                              ├──▶ PostgreSQL              │
│       │                              │                             │
│  firewall.py ◀── TRIGGER ────── ai_engine/model.py               │
│       │                              │                             │
│       │                              │     REST API                │
│       │                              ├─────────────────────────▶  │
│       │                              │                    React    │
│       │                              │                  Dashboard  │
│       │                              │                             │
│  blocked_ips.json ◀── READ ──── backend.py                        │
│                                                                    │
└────────────────────────────────────────────────────────────────────┘
```

---

## 3. Step-by-Step Integration Guide

### Step 1: Backend Migration (🔒 Cyber → Priority)

**Current:** `backend.py` (Flask)  
**Target:** `backend.py` (FastAPI)

**Changes needed:**
```diff
- from flask import Flask, request, jsonify
+ from fastapi import FastAPI
+ from fastapi.middleware.cors import CORSMiddleware
+ from pydantic import BaseModel
+ import uvicorn

- app = Flask(__name__)
+ app = FastAPI(title="MedShield Edge AI", version="1.0.0")
+ app.add_middleware(
+     CORSMiddleware,
+     allow_origins=["*"],
+     allow_credentials=True,
+     allow_methods=["*"],
+     allow_headers=["*"],
+ )

+ class PacketData(BaseModel):
+     src_ip: str
+     dst_ip: str
+     dst_port: int = 80
+     packet_length: int
+     protocol: str = "TCP"
+     timestamp: str = ""

- @app.route("/packet", methods=["POST"])
- def receive_packet():
-     data = request.json
+ @app.post("/packet")
+ async def receive_packet(data: PacketData):

-     src_ip = data["src_ip"]
-     length = data["packet_length"]
+     src_ip = data.src_ip
+     length = data.packet_length

     # ... rest of logic stays similar

- app.run(host="0.0.0.0", port=8000)
+ if __name__ == "__main__":
+     uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
```

**Updated `requirements.txt`:**
```
fastapi
uvicorn[standard]
scapy
requests
pydantic
sqlalchemy
psycopg2-binary
scikit-learn
joblib
numpy
```

---

### Step 2: AI Engine Integration (💻 Dev)

**Where it connects in the flow:**

```python
# In backend.py — after receiving packet data
from ai_engine.model import AnomalyDetector
from ai_engine.feature_extractor import FeatureExtractor
from ai_engine.trust_score import TrustScoreEngine

# Initialize once at startup
detector = AnomalyDetector(threshold=65)
extractor = FeatureExtractor()
trust_engine = TrustScoreEngine()

@app.post("/packet")
async def receive_packet(data: PacketData):
    # 1. Extract features (💻 Dev code)
    features = extractor.extract(data.dict())
    
    # 2. Run AI detection (💻 Dev code)
    result = detector.predict(features)
    
    # 3. Update trust score (💻 Dev code)
    trust_score = trust_engine.update_score(data.src_ip, result["anomaly_score"])
    
    # 4. Auto-block if needed (🔒 Cyber code)
    if result["action"] == "block_ip":
        firewall.block_ip(data.src_ip, reason=f"AI Anomaly Score: {result['anomaly_score']}")
    
    # 5. Store in DB (💻 Dev code)
    # db.save_packet_log(data, result)
    
    return {
        "status": result["action"],
        "anomaly_score": result["anomaly_score"],
        "trust_score": trust_score,
        "is_anomaly": result["is_anomaly"]
    }
```

---

### Step 3: Frontend API Client (💻 Dev)

**Create:** `medshield-edge-ai/src/lib/api.ts`

```typescript
const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export const api = {
  // Dashboard stats
  getStats: async () => {
    const res = await fetch(`${API_BASE}/stats`);
    return res.json();
  },

  // Alerts
  getAlerts: async (severity?: string) => {
    const params = severity ? `?severity=${severity}` : '';
    const res = await fetch(`${API_BASE}/alerts${params}`);
    return res.json();
  },

  // Devices
  getDevices: async () => {
    const res = await fetch(`${API_BASE}/devices`);
    return res.json();
  },

  // Firewall rules
  getFirewallRules: async () => {
    const res = await fetch(`${API_BASE}/firewall/rules`);
    return res.json();
  },

  toggleFirewallRule: async (id: number, enabled: boolean) => {
    const res = await fetch(`${API_BASE}/firewall/rules/${id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ enabled }),
    });
    return res.json();
  },

  // Logs
  getLogs: async (search?: string) => {
    const params = search ? `?search=${search}` : '';
    const res = await fetch(`${API_BASE}/logs${params}`);
    return res.json();
  },

  // Trust scores
  getTrustScores: async () => {
    const res = await fetch(`${API_BASE}/trust-scores`);
    return res.json();
  },
};
```

**Usage in React components (with React Query):**
```typescript
// In any page component
import { useQuery } from '@tanstack/react-query';
import { api } from '@/lib/api';

export default function Alerts() {
  const { data, isLoading, error } = useQuery({
    queryKey: ['alerts'],
    queryFn: api.getAlerts,
    refetchInterval: 5000, // Poll every 5 seconds
  });

  if (isLoading) return <LoadingSpinner />;
  if (error) return <ErrorState />;
  
  return (
    // ... render with data.alerts
  );
}
```

---

## 4. Environment Variables

### Backend (.env)
```env
# Database
DATABASE_URL=postgresql://medshield:secure_password@localhost:5432/medshield

# AI Engine
ANOMALY_THRESHOLD=65
MODEL_RETRAIN_INTERVAL_HOURS=24
MODEL_PATH=./ai_engine/models/isolation_forest.joblib

# Firewall
BLOCKLIST_PATH=./blocked_ips.json
ENABLE_IPTABLES=true  # false for Windows dev, true for Linux/Docker

# Server
HOST=0.0.0.0
PORT=8000
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
```

### Frontend (.env)
```env
VITE_API_URL=http://localhost:8000
```

---

## 5. Running the Project Locally

### Quick Start (Development)

**Terminal 1 — PostgreSQL (Docker):**
```bash
docker run -d --name medshield-db \
  -e POSTGRES_DB=medshield \
  -e POSTGRES_USER=medshield \
  -e POSTGRES_PASSWORD=secure_password \
  -p 5432:5432 \
  postgres:15
```

**Terminal 2 — Backend (FastAPI):**
```bash
cd network_monitor_project
pip install -r requirements.txt
python backend.py
# FastAPI running at http://localhost:8000
# Swagger docs at http://localhost:8000/docs
```

**Terminal 3 — Frontend (React):**
```bash
cd medshield-edge-ai
npm install
npm run dev
# Dashboard at http://localhost:5173
```

**Terminal 4 — Sniffer (requires admin/root):**
```bash
cd network_monitor_project
# Linux: sudo python sniffer.py
# Windows: Run as Administrator → python sniffer.py
```

### Production (Docker Compose):
```bash
docker-compose up --build
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

---

## 6. Key Data Contracts

### Packet Data (Sniffer → Backend)
Both 🔒 Cyber and 💻 Dev must agree on this format:

```json
{
    "src_ip": "192.168.1.10",
    "dst_ip": "192.168.1.100",
    "dst_port": 443,
    "packet_length": 1500,
    "protocol": "TCP",
    "timestamp": "2026-03-09T14:32:07.234Z"
}
```

### Alert Object (Backend → Frontend)
```json
{
    "id": 1,
    "severity": "critical",
    "message": "Unauthorized TLS handshake from 192.168.4.107",
    "source": "AI Engine",
    "timestamp": "2026-03-09T14:32:07Z",
    "acknowledged": false
}
```

### Device Object (Backend → Frontend)
```json
{
    "id": "MED-CT-01",
    "name": "CT Scanner - Bay 1",
    "type": "Medical Imaging",
    "ip": "192.168.1.10",
    "status": "online",
    "risk": "safe",
    "trust_score": 0.95,
    "last_seen": "2026-03-09T14:30:00Z"
}
```

### Firewall Rule (Backend → Frontend)
```json
{
    "id": 1,
    "name": "AI Auto-Block: 192.168.4.107",
    "source": "192.168.4.107",
    "destination": "Any",
    "port": "*",
    "protocol": "Any",
    "action": "block",
    "enabled": true,
    "ai_generated": true,
    "hits": 89
}
```

---

## 7. Testing Strategy

### For 🔒 Cyber:
```bash
# Test sniffer output
python sniffer.py  # Verify packets are captured

# Test backend endpoint
curl -X POST http://localhost:8000/packet \
  -H "Content-Type: application/json" \
  -d '{"src_ip":"192.168.1.10","dst_ip":"192.168.1.100","dst_port":443,"packet_length":500}'
# Expected: {"status":"normal", ...}

# Test with suspicious packet
curl -X POST http://localhost:8000/packet \
  -H "Content-Type: application/json" \
  -d '{"src_ip":"10.0.3.88","dst_ip":"8.8.8.8","dst_port":443,"packet_length":5000}'
# Expected: {"status":"suspicious", "action":"block_ip", ...}
```

### For 💻 Dev:
```bash
# Test AI model
cd ai_engine
python -c "
from model import AnomalyDetector
from feature_extractor import FeatureExtractor

detector = AnomalyDetector()
extractor = FeatureExtractor()

# Normal traffic
features = extractor.extract({'packet_length': 500, 'dst_port': 443, 'protocol': 'TCP'})
result = detector.predict(features)
print('Normal:', result)

# Suspicious traffic
features = extractor.extract({'packet_length': 5000, 'dst_port': 31337, 'protocol': 'TCP'})
result = detector.predict(features)
print('Suspicious:', result)
"
```

### For Frontend:
```bash
# Run in dev mode with API
cd medshield-edge-ai
VITE_API_URL=http://localhost:8000 npm run dev

# Check browser console for API errors
# All pages should load data from backend instead of mock data
```

---

## 8. Troubleshooting Common Issues

| Issue                                  | Solution                                              |
|----------------------------------------|-------------------------------------------------------|
| Sniffer permission denied              | Run with `sudo` (Linux) or Admin (Windows)            |
| Backend connection refused             | Check port 8000, ensure FastAPI is running            |
| CORS error in browser                  | Verify CORS middleware in FastAPI allows frontend URL  |
| AI model not trained                   | Run `python train.py` first to generate initial model  |
| PostgreSQL connection error            | Check Docker container is running, verify credentials  |
| Frontend shows mock data              | Check `VITE_API_URL` env variable, verify API up      |
| iptables command not found (Windows)   | Set `ENABLE_IPTABLES=false` for Windows dev           |
| Packet capture shows nothing           | Check network interface selection in sniffer.py        |

---

## 9. Hackathon Demo Checklist

### Pre-Demo Setup:
- [ ] PostgreSQL running (Docker)
- [ ] FastAPI backend running with AI engine
- [ ] React dashboard running and connected to API
- [ ] Traffic simulator script ready
- [ ] One browser tab open to dashboard
- [ ] Terminal visible for sniffer output (shows dramatic packet captures)

### Demo Script (5 minutes):
1. **[0:00]** Show dashboard — everything green, normal traffic
2. **[0:30]** Start traffic simulator — show normal medical traffic  
3. **[1:00]** Trigger attack scenario — show anomaly score spike on chart
4. **[1:30]** Show AI detecting threat → alert appears in real-time
5. **[2:00]** Show auto-block → IP appears in Firewall rules as "AI Auto-Block"
6. **[2:30]** Show device trust score dropping for compromised device
7. **[3:00]** Navigate to Architecture page — explain the pipeline
8. **[3:30]** Show logs page — detailed event stream
9. **[4:00]** Highlight: "We NEVER decrypt patient data. Zero privacy violation."
10. **[4:30]** Show Settings page — configurable AI parameters
11. **[5:00]** Close with impact statement and future scope

### Key Talking Points:
- 🏥 "Healthcare is the #1 targeted industry for ransomware"
- 🔒 "We analyze encrypted traffic WITHOUT decrypting — HIPAA compliant"
- 🤖 "AI detects anomalies in packet metadata — size, timing, frequency"
- ⚡ "Auto-blocks threats in under 2 seconds"
- 🏁 "Deployed at the edge — works even if internet goes down"

---

> **Document Status**: ✅ Final  
> **Last Updated**: March 9, 2026

# 🔒 Cybersecurity Lead (Cyber) Task List

Focused tasks for hospital network security, packet capture, and firewall automation.

## 🔴 Priority 0 (Must Do)
- [ ] **FastAPI Migration**: Convert `backend.py` from Flask to FastAPI. Ensure Pydantic validation is in place.
- [ ] **Enhanced Sniffing**: Update `sniffer.py` to extract `dst_port`, `protocol`, and `timestamp` from raw packets.
- [ ] **Auto-Block Engine**: Create `firewall.py` to execute `iptables` commands based on AI anomaly scores.
- [ ] **E2E Pipeline Check**: Verify packets reach the backend and trigger blocks during an attack simulation.

## 🟠 Priority 1 (Should Do)
- [ ] **Hospital Simulation**: Build a script that mimics multiple medical devices (IPS 192.168.1.x) sending normal DICOM traffic.
- [ ] **Attack Simulator**: Script to simulate brute-force and exfiltration patterns for the demo.
- [ ] **TLS Monitoring**: Detect Client/Server Hello patterns and suspicious cipher suites in metadata.

## 🟡 Priority 2 (Nice to Have)
- [ ] **Key Rotation**: OpenSSL script to rotate internal JWT/API keys.
- [ ] **Security Review**: Scrub code for hardcoded secrets or injection vulnerabilities.

# 💻 Full-Stack Developer (Dev) Task List

Focused tasks for AI/ML implementation, backend services, and dashboard integration.

## 🔴 Priority 0 (Must Do)
- [ ] **AI Engine Core**: Implement `IsolationForest` in `ai_engine/model.py`. Normalize scores to 0-100 range.
- [ ] **Feature Pipeline**: Build the extractor to convert packet metadata (size, port, proto) into ML vectors.
- [ ] **Dashboard Integration**: Connect the React frontend to the live FastAPI endpoints. Remove all mock data.
- [ ] **Real-time Updates**: Set up polling or WebSockets to show the "Traffic Chart" moving in real-time.

## 🟠 Priority 1 (Should Do)
- [ ] **PostgreSQL Setup**: Define SQLAlchemy models for logs, devices, and alerts.
- [ ] **Trust Score Engine**: Implement logic to decay/increase device trust based on behavior history.
- [ ] **API Layer EXtension**: Complete `/stats`, `/alerts`, and `/devices` endpoints with full DB connectivity.

## 🟡 Priority 2 (Nice to Have)
- [ ] **Dockerization**: Create `docker-compose.yml` to spin up the DB, Backend, and Frontend in one command.
- [ ] **Responsive Polish**: Final UI tweaks to ensure the "Cyber-Grid" background looks premium on all screens.

# Agentic Data Pipeline Governance System

## Project Overview
This repository implements a production-grade, multi-agent AI system designed for enterprise data pipeline governance. By leveraging **Groq's Llama 3.1 8b** model, the system orchestrates complex workflows, autonomously resolves data quality issues, and provides executive-level summaries of data health.

### Domain: Enterprise Data Engineering & Governance
The solution addresses the critical business problem of maintaining data integrity, compliance, and infrastructure optimization in high-velocity data environments where manual oversight is unscalable.

---

## 🏗 End-to-End Architecture
The project demonstrates four industry-standard architectural patterns for AI agents:

### 1. Supervisor Pattern (Centralized)
- **Coordinator**: A central agent orchestrating specialized workers.
- **Workflow**: Ingestion → Validation → Optimization → Governance.
- **Best For**: Deterministic workflows requiring a "single source of truth" orchestrator.

### 2. Swarm Pattern (Decentralized)
- **Collaboration**: Agents communicate via a shared `context.py` (Blackboard Pattern).
- **Workflow**: Autonomous "react-and-update" cycles.
- **Best For**: Complex, non-linear issue resolution like schema drift or policy reviews.

### 3. Sequential Pipeline Pattern
- **Workflow**: Functional chaining of agents where each stage transforms the payload for the next.
- **Best For**: ETL/ELT pipelines following the **Bronze-Silver-Gold** architecture.

### 4. Hierarchical Multi-Agent Architecture
- **Global Coordinator**: Orchestrates Domain Supervisors.
- **Supervisors**: Manage specialized workers (Data workers vs. Governance workers).
- **Best For**: Large-scale enterprise systems requiring delegated authority and domain isolation.

---

## 🚀 Advanced Engineering Concepts

### Data Layering (Bronze-Silver-Gold)
- **Bronze**: Raw ingestion (`ingestion_worker`).
- **Silver**: Validated and scrubbed data (`validation_worker`, `governance_worker`).
- **Gold**: Optimized and aggregated business-ready insights (`optimization_agent`).

### Observability & Monitoring
- **OpenTelemetry Simulation**: Integrated logging of spans and traces to monitor agent latency and success rates.
- **Prometheus/Grafana Integration**: Conceptual hooks for monitoring metrics like `null_count` severity and `governance_pass_rate`.

### Resilience & Scalability
- **Idempotency**: All agents are designed to be idempotent; re-running an agent on the same data state produces the same side-effects.
- **Retry Mechanisms**: Implemented using `tenacity` with exponential backoff to handle intermittent API failures.
- **State Management**: Shared context for Swarm patterns and Redis-based memory persistence for long-running sessions.

---

## 🛠 Tech Stack
- **LLM**: Groq Llama 3.1 8b (via `langchain-groq`)
- **Language**: Python 3.10+
- **Data Handling**: Pandas
- **Resilience**: Tenacity
- **Security**: `.env` based credential management & Git masking.

---

## 📂 Folder Structure
```bash
lab4.1/
├── lab1_supervisor/     # Centralized orchestration
├── lab2_swarm/          # Decentralized collaboration
├── lab3_sequential/     # Deterministic pipeline
├── lab4_hierarchical/   # Tiered enterprise architecture
├── utils/               # Shared logic (Retry, Redis, Kafka, Logging)
├── agents/              # Shared LLM utilities
├── data/                # Mock datasets
└── archive.md           # Engineering log & iteration history
```

---

## 📈 Future Improvements
- **Schema Drift Auto-Healing**: Using LLM to generate SQL DDL statements to automatically fix schema drift.
- **Vector Memory**: Integrating Pinecone or Weaviate for agents to remember past governance decisions.
- **Real-time Streaming**: Full integration with Kafka for event-driven agent triggers.

---

## 👨‍💻 Author
**Senior Data Engineer / Solution Architect**
Documentation generated for technical presentation and interview preparation.

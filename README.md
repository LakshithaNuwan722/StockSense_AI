<div align="center">

# 🧠 StockSense AI

### Multi-Agent ERP Intelligence Platform

**Natural language. Real-time insights. Enterprise-grade AI.**

[![React](https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev)
[![Vite](https://img.shields.io/badge/Vite-8-646CFF?style=for-the-badge&logo=vite&logoColor=white)](https://vite.dev)
[![Node.js](https://img.shields.io/badge/Node.js-18+-339933?style=for-the-badge&logo=node.js&logoColor=white)](https://nodejs.org)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![LangGraph](https://img.shields.io/badge/LangGraph-Orchestration-FF6B35?style=for-the-badge)](https://langchain-ai.github.io/langgraph/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://postgresql.org)

</div>

---

## 📖 Overview

**StockSense AI** is a production-inspired, multi-agent inventory intelligence system that lets business users query their ERP data using plain English — no SQL, no dashboards, no friction.

Powered by **LangGraph**-orchestrated specialist AI agents, StockSense AI translates natural language questions into real-time inventory insights, demand forecasts, and automated executive reports — bridging the gap between complex enterprise data and actionable decision-making.

> **Inspiration:** Built to mirror enterprise-grade systems like Fortude's *Charlie*, demonstrating that AI-driven ERP intelligence is achievable with modern open-source tooling.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🗣️ **Natural Language Querying** | Ask business questions in plain English — get precise SQL-backed answers |
| 📈 **Demand Forecasting** | Predict stockouts and replenishment needs from historical sales data |
| 📄 **Automated Report Generation** | RAG-powered executive summaries from product manuals and live data |
| 🚨 **Real-Time Stock Alerts** | Live dashboard panel surfacing low-stock items as they are detected |
| 🔗 **Webhook Integration** | Accept ERP stock update events via a REST webhook endpoint |
| 🤖 **Multi-Agent Orchestration** | Three specialist agents coordinated by a LangGraph supervisor |

---

## 🏗️ System Architecture

```
┌────────────────────────────────────────────┐
│              React Frontend                │
│     (Chat UI · Alert Panel · Dashboard)    │
└─────────────────────┬──────────────────────┘
                      │  REST / HTTP
┌─────────────────────▼──────────────────────┐
│          Node.js + Express API Layer       │
│     (Routing · Auth middleware · Proxy)    │
└─────────────────────┬──────────────────────┘
                      │  HTTP
┌─────────────────────▼──────────────────────┐
│       Python FastAPI + LangGraph Engine    │
│                                            │
│  ┌─────────────┐  ┌──────────────────────┐ │
│  │  Supervisor │  │   ChromaDB (Vector)  │ │
│  │ Orchestrator│  │  HuggingFace Embeds  │ │
│  └──────┬──────┘  └──────────────────────┘ │
│         │                                  │
│   ┌─────┼──────────────┐                   │
│   ▼     ▼              ▼                   │
│ ┌─────┐ ┌──────────┐ ┌────────┐            │
│ │ INV │ │ FORECAST │ │ REPORT │            │
│ │Agent│ │  Agent   │ │ Agent  │            │
│ └──┬──┘ └────┬─────┘ └───┬────┘            │
└────┼─────────┼───────────┼────────────────┘
     │         │           │  SQL / RAG
┌────▼─────────▼───────────▼────────────────┐
│           PostgreSQL Database              │
│     (Inventory · Sales · Products)        │
└────────────────────────────────────────────┘
```

### Agent Responsibilities

| Agent | Role |
|---|---|
| **Inventory Agent** | Translates NL queries into SQL; fetches real-time stock levels |
| **Forecast Agent** | Analyzes historical sales to predict demand and flag stockout risk |
| **Report Agent** | Combines live data with RAG over product manuals to generate executive summaries |

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Frontend** | React 19 + Vite 8 | Interactive chat UI and alerts dashboard |
| **API Gateway** | Node.js + Express | Request routing, middleware, webhook handling |
| **Agent Engine** | Python + FastAPI | Agent orchestration, tool execution |
| **Orchestration** | LangGraph | Multi-agent supervisor pattern |
| **LLM** | Groq · `llama-3.3-70b-versatile` | Fast inference for all agents |
| **Database** | PostgreSQL | Primary ERP data store |
| **Vector Store** | ChromaDB | Document embeddings for RAG retrieval |
| **Embeddings** | HuggingFace Transformers | Semantic search over product manuals |
| **HTTP Client** | Axios | Frontend ↔ backend communication |

---

## 📁 Project Structure

```
stocksense-ai/
├── frontend/               # React + Vite web application
│   ├── src/
│   │   ├── components/
│   │   │   ├── ChatBox.jsx         # Natural language chat interface
│   │   │   └── AlertPanel.jsx      # Real-time stock alert panel
│   │   ├── App.jsx
│   │   └── index.css
│   └── package.json
│
├── backend-node/           # Node.js + Express API gateway
│   └── server.js
│
├── agent-engine/           # Python multi-agent system
│   ├── agents/
│   │   ├── inventory_agent.py      # SQL-based inventory queries
│   │   ├── forecast_agent.py       # Demand prediction logic
│   │   └── report_agent.py         # RAG-powered report generation
│   ├── rag/                        # RAG pipeline and chunking
│   ├── docs/                       # Product manuals for RAG ingestion
│   ├── orchestrator.py             # LangGraph supervisor
│   ├── db_tools.py                 # PostgreSQL query tools
│   └── main.py                     # FastAPI application entry point
│
├── database/               # Schema and seed data
│   ├── schema.sql
│   └── seed_data.sql
│
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

Ensure the following are installed on your machine:

- **Node.js** `18+`
- **Python** `3.10+`
- **PostgreSQL** (running instance)
- A **Groq API Key** — get one free at [console.groq.com](https://console.groq.com)

---

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/stocksense-ai.git
cd stocksense-ai
```

---

### 2. Configure the Database

```bash
# Create the database
createdb stocksense

# Apply schema and seed data
psql -U postgres -d stocksense -f database/schema.sql
psql -U postgres -d stocksense -f database/seed_data.sql
```

---

### 3. Start the Agent Engine (Python)

```bash
cd agent-engine

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate        # macOS/Linux
# venv\Scripts\activate         # Windows

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
cp .env.example .env
# Edit .env — add your GROQ_API_KEY and DATABASE_URL

# Start the FastAPI server
uvicorn main:app --reload --port 8000
```

> The agent engine will be available at `http://localhost:8000`

---

### 4. Start the Node.js Backend

```bash
cd backend-node
npm install

# Configure environment variables
cp .env.example .env
# Edit .env — set AGENT_ENGINE_URL=http://localhost:8000

node server.js
```

> The API gateway will be available at `http://localhost:3001`

---

### 5. Start the React Frontend

```bash
cd frontend
npm install
npm run dev
```

> The web app will be available at `http://localhost:5173`

---

## 💬 Demo Queries

Once running, try these natural language queries in the chat interface:

```
"Which products are running low on stock?"
"When will Wireless Mouse run out of inventory?"
"Give me a full executive inventory report."
"What is the lead time for Bluetooth Speaker?"
"Which items have the highest sales velocity this month?"
"Forecast demand for USB-C Hub over the next 30 days."
```

---

## 🔗 Webhook Integration

StockSense AI supports real-time ERP stock update events via webhook:

```http
POST /webhook/stock-update
Content-Type: application/json

{
  "product_id": "SKU-1042",
  "quantity_remaining": 5,
  "warehouse": "WH-East"
}
```

Low-stock events are automatically surfaced in the frontend **Alert Panel** in real time.

---

## 🧩 Environment Variables

### `agent-engine/.env`

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | Your Groq API key for LLM inference |
| `DATABASE_URL` | PostgreSQL connection string |
| `CHROMA_PERSIST_DIR` | Path for ChromaDB persistence (default: `./chroma_db`) |

### `backend-node/.env`

| Variable | Description |
|---|---|
| `AGENT_ENGINE_URL` | URL of the Python FastAPI agent engine |
| `PORT` | Port for the Node.js server (default: `3001`) |

---

## 🛣️ Roadmap

- [ ] Authentication & multi-user session management
- [ ] Streaming agent responses via Server-Sent Events
- [ ] Time-series charts for demand visualization
- [ ] Docker Compose for one-command setup
- [ ] Agent memory and conversation history persistence
- [ ] Support for additional LLM providers (OpenAI, Gemini)

---

## 👨‍💻 Author

Built as a portfolio project to demonstrate **production-grade multi-agent AI system** development using modern open-source tooling.

> *LangGraph · LangChain · FastAPI · React · Node.js · PostgreSQL · ChromaDB*

---

<div align="center">

**⭐ If you found this useful, give it a star!**

</div>

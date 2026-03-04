# AI Enterprise Chatbots

A unified Python repository containing two terminal-based AI chatbots powered by the **Groq LLM API**:

1. **Inventory Chatbot** – SQL-based conversational AI for enterprise inventory data (SQLite)
2. **Knowledge Graph Chatbot** – Neo4j-based conversational AI for graph CRUD operations

Both bots run from the terminal only. No web UI or REST APIs.

---

## Project Overview

### Inventory Chatbot (SQL-Based)

Translates natural language into SQL, executes queries against SQLite, and returns answers in plain English. Features:

- Natural language → SQL translation
- Self-correction when SQL fails
- Business rules: active-only records, excludes disposed assets
- Chitchat handling (hello, thanks, goodbye)
- Graph-based state machine

### Knowledge Graph Chatbot (Neo4j-Based)

Manages a flexible knowledge graph with Person, Company, and Concept nodes. Features:

- Intent classification: add, inquire, update, delete
- Dynamic Cypher generation (parameterized)
- Natural language summaries of results

---

## Installation

```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

---

## Environment Setup

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

Required variables:

```
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.3-70b-versatile

NEO4J_URI=neo4j://localhost:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=your_password

INVENTORY_DB_PATH=data/inventory.db
```

---

## Run Inventory Bot

1. Initialize the database and seed data:

```bash
python data/seed_data.py
```

2. Start the inventory chatbot:

```bash
python inventory_bot/main.py
```

Example prompts: *"How many active customers do we have?"*, *"List all vendors"*, *"What assets are at Site 1?"*.

---

## Run Graph Bot

Ensure Neo4j is running and reachable. Then:

```bash
python graph_bot/main.py
```

Example prompts: *"Add a person named Alice"*, *"Who knows Bob?"*, *"List all companies"*.

---

## Architecture

### Inventory Bot – Node-Based State Machine

```
User Input → Intent Detector → Chitchat? → Responder
                    ↓
                  Query?
                    ↓
            SQL Generator → SQL Executor → Error? → SQL Corrector → Retry
                    ↓                            ↓
                 Success ←───────────────────────┘
                    ↓
               Responder → User
```

- **Intent Detector**: Routes greetings/thanks/goodbye to chitchat; otherwise to SQL flow.
- **SQL Generator**: Converts NL to SELECT using schema context and business rules.
- **SQL Executor**: Runs only SELECT queries.
- **SQL Corrector**: On failure, sends error + query to LLM for a fixed SQL and retries once.
- **Responder**: Turns result rows into a natural language answer.

### Graph Bot – Intent-Driven Flow

```
User Input → Intent Classifier → Cypher Builder → Graph Executor → Neo4j
                                       ↓
                              Response Synthesizer → User
```

- **Intent Classifier**: add | inquire | update | delete.
- **Cypher Builder**: Produces parameterized Cypher for each intent.
- **Graph Executor**: Runs validated Cypher on Neo4j.
- **Response Synthesizer**: Summarizes execution results in natural language.

---

## Security Considerations

| Area | Mitigation |
|------|------------|
| **SQL injection** | Only SELECT allowed; blocked keywords (INSERT, UPDATE, DELETE, DROP, etc.); query validation before execution |
| **Cypher safety** | All values passed as parameters; blocked patterns (EXPLAIN, PROFILE, system procedures) |
| **LLM hallucination** | Schema and rules in prompts; SQL/Cypher validation before execution; limited retries for correction |
| **Secrets** | All credentials via environment variables; no hardcoded secrets |

---

## Project Structure

```
ai_enterprise_chatbots/
├── inventory_bot/
│   ├── main.py
│   ├── state_machine.py
│   ├── sql_generator.py
│   ├── sql_executor.py
│   ├── sql_corrector.py
│   ├── responder.py
│   ├── prompts.py
│   └── schema_context.py
├── graph_bot/
│   ├── main.py
│   ├── intent_classifier.py
│   ├── cypher_builder.py
│   ├── graph_executor.py
│   ├── response_synthesizer.py
│   └── prompts.py
├── shared/
│   ├── llm_client.py
│   ├── config.py
│   └── utils.py
├── data/
│   ├── schema.sql
│   └── seed_data.py
├── diagrams/
│   ├── inventory_architecture.mmd
│   └── graph_architecture.mmd
├── requirements.txt
├── .env.example
└── README.md
```

---

## Requirements

- Python 3.9+
- Groq API key
- Neo4j (for the graph bot)
- SQLite (for the inventory bot; included with Python)

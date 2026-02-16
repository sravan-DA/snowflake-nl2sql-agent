# snowflake-nl2sql-agent

Natural language to SQL application built with Python, OpenAI, and Snowflake.  
The system converts user questions into validated Snowflake SELECT queries and executes them through a secure connector.

---

## Overview

This project demonstrates how Large Language Models (LLMs) can be integrated into a Snowflake-based data platform to enable controlled natural language querying.

Application flow:

1. User submits a natural language query.
2. OpenAI generates a constrained SQL SELECT statement.
3. The SQL is executed against Snowflake.
4. Results are returned via a Streamlit interface.

The implementation enforces:

- Read-only access (SELECT only)
- Fully qualified table names
- Explicit column selection
- Automatic LIMIT enforcement
- Environment-based credential management

---

## Architecture

Frontend:
- Streamlit

LLM Layer:
- OpenAI (gpt-4o-mini)

Data Platform:
- Snowflake

Connector:
- snowflake-connector-python

Language:
- Python 3.12

Security:
- Environment variables
- .gitignore exclusion
- No hardcoded credentials

---

## Project Structure

snowflake-nl2sql-agent/
│
├── app.py
├── requirements.txt
├── .gitignore
│
└── nl2sql_agent/
├── agent.py
├── prompts.py
└── snowflake_tool.py

---
## Security Model

- Credentials are stored as environment variables.
- `.env` files are excluded via `.gitignore`.
- No secrets are committed to source control.
- Only SELECT statements are permitted.
- SQL is constrained via strict system prompt rules.

Required environment variables:

OPENAI_API_KEY  
SNOWFLAKE_ACCOUNT  
SNOWFLAKE_USER  
SNOWFLAKE_PASSWORD  
SNOWFLAKE_WAREHOUSE  
SNOWFLAKE_DATABASE  
SNOWFLAKE_SCHEMA  
SNOWFLAKE_ROLE  

---

## Example Schema

AGENTIC_DB.PUBLIC.CUSTOMERS  
AGENTIC_DB.PUBLIC.ORDERS  

The model is restricted to these tables.

---

## Local Setup

Clone repository:
git clone <https://github.com/sravan-DA/snowflake-nl2sql-agent>
cd snowflake-nl2sql-agent

-- 

## Create virtual environment:

python -m venv .venv
source .venv/bin/activate

--
## Install dependencies:

pip install -r requirements.txt

--

## Run application:

streamlit run app.py

--

## Engineering Focus Areas

- AI-assisted query generation
- Secure Snowflake connectivity
- Modular Python architecture
- Separation of concerns
- Controlled SQL generation
- Production-oriented secret handling

---

## Future Enhancements

- SQL validation layer before execution
- Query logging and audit tracking
- Role-based access enforcement
- CI/CD integration
- Containerization (Docker)






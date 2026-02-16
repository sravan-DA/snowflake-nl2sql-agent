import streamlit as st
from nl2sql_agent.agent import question_to_sql
from nl2sql_agent.snowflake_tool import run_sql

st.set_page_config(page_title="Snowflake NL→SQL Agent", layout="wide")
st.title("Snowflake Agentic AI: Natural Language → SQL → Results")

q = st.text_area("Ask a question", placeholder="Top 20 customers by total revenue in last 90 days")

if st.button("Run"):
    if not q.strip():
        st.warning("Type a question first.")
    else:
        with st.spinner("Generating SQL..."):
            sql = question_to_sql(q)

        st.subheader("Generated SQL")
        st.code(sql, language="sql")

        with st.spinner("Running in Snowflake..."):
            try:
                df = run_sql(sql)
                st.subheader("Results")
                st.dataframe(df, use_container_width=True)
            except Exception as e:
                st.error(f"Snowflake error: {e}")

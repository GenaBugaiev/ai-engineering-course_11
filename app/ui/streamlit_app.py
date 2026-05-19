import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT_DIR))

import streamlit as st
import time

from app.agents.main_agent import route_question
from app.agents.baseline_agent import ask_baseline_agent

st.set_page_config(
    page_title="Personal Finance Coach",
    page_icon="💸",
    layout="wide",
)

st.title("💸 Personal Finance Coach")
st.caption("Multi-Agent Orchestration")

architecture = st.sidebar.selectbox(
    "Architecture",
    ["crew", "baseline"],
)

model = st.sidebar.selectbox(
    "Model",
    ["openai/gpt-4o-mini"],
)

question = st.text_input(
    "Запит",
    placeholder="Наприклад: Де я можу зекономити 200 доларів?",
)

if st.button("Submit"):
    if not question.strip():
        st.warning("Введи запит.")
    else:
        start = time.time()

        with st.spinner("Агенти аналізують запит..."):
            if architecture == "crew":
                answer = route_question(question)
            else:
                answer = ask_baseline_agent(question)

        latency_ms = round((time.time() - start) * 1000, 2)

        st.subheader("Відповідь")
        st.write(answer)

        with st.expander("Trace"):
            st.write({
                "architecture": architecture,
                "model": model,
                "latency_ms": latency_ms,
                "note": "Minimal trace. Detailed LangSmith traces will be added later.",
            })
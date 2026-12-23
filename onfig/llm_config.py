
import os
import streamlit as st
from crewai import LLM


def get_groq_llm():

    api_key = os.getenv("GROQ_API_KEY", "")

    try:
        api_key = st.secrets.get("GROQ_API_KEY", api_key)
    except Exception:
        pass

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing. "
            "Please configure it in Streamlit Secrets."
        )

    return LLM(
        model="groq/openai/gpt-oss-120b",
        api_key=api_key,
        temperature=0.2,
        timeout=120,
        max_tokens=3000
    )

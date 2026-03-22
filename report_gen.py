import streamlit as st
import os
import pandas as pd
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def report_generator(df):
    st.title("📘 ScholarIQ — AI Report Generator")

    if df is None:
        st.warning("Upload a dataset first.")
        return

    api_key = os.getenv("SAMBANOVA_API_KEY")
    if not api_key:
        st.error("Missing SAMBANOVA_API_KEY in .env")
        return

    client = OpenAI(
        api_key=api_key,
        base_url="https://api.sambanova.ai/v1",
    )

    if st.button("Generate Report"):
        with st.spinner("AI analyzing academic performance…"):

            prompt = f"""
            You are an academic analysis assistant.
            Analyze the following student dataset and generate a full academic report.

            Columns: {list(df.columns)}
            Sample:
            {df.head().to_string()}

            Include:
            - Overall Summary
            - Academics Breakdown
            - Attendance Insights
            - Strengths and Weaknesses
            - Patterns & Trends
            - Risk Factors
            - Predictions
            - Actionable Recommendations
            """

            try:
                response = client.chat.completions.create(
                    model="llama3-8b",
                    messages=[{"role": "user", "content": prompt}],
                )

                message = response.choices[0].message
                report_text = getattr(message, "content", None)
                if not report_text and isinstance(message, dict):
                    report_text = message.get("content", "")
            except Exception as e:
                st.error(f"Failed to generate report: {e}")
                return

        st.subheader("📄 Generated Report")
        if report_text:
            st.write(report_text)
        else:
            st.warning("No report text was returned by the model.")

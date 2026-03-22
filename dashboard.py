import streamlit as st
import plotly.express as px

# --- Card Component ---
def metric_card(label, value, icon):
    st.markdown(
        f"""
        <div style="
            padding: 18px;
            border-radius: 15px;
            background-color: #ffffff10;
            backdrop-filter: blur(4px);
            border: 1px solid rgba(255,255,255,0.15);
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
            text-align: center;
        ">
            <div style="font-size: 28px;">{icon}</div>
            <div style="font-size: 14px; opacity: 0.8;">{label}</div>
            <div style="font-size: 22px; font-weight: 600; margin-top: 5px;">
                {value}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def dashboard(df):
    st.title("📊 ScholarIQ Dashboard")
    st.write("A clean overview of your uploaded dataset with quick insights.")

    if df is None:
        st.warning("Upload a dataset in the sidebar to view your dashboard.")
        return

    # --- KPI CARDS ---
    st.subheader("📌 Key Performance Indicators")

    col1, col2, col3 = st.columns(3)

    if "Marks" in df.columns:
        avg_score = round(df["Marks"].mean(), 2)
        highest = df["Marks"].max()
        lowest = df["Marks"].min()

        with col1:
            metric_card("Average Score", avg_score, "📘")

        with col2:
            metric_card("Highest Score", highest, "🏆")

        with col3:
            metric_card("Lowest Score", lowest, "⚠️")

    else:
        with col1:
            metric_card("Total Rows", len(df), "📄")

        with col2:
            metric_card("Columns", len(df.columns), "📊")

        with col3:
            metric_card("Missing Values", df.isnull().sum().sum(), "❗")

    st.markdown("---")

    # --- Quick Visuals ---
    st.subheader("📈 Trends & Analysis")

    num_cols = df.select_dtypes(include=["int", "float"]).columns

    if len(num_cols) >= 2:
        fig = px.line(
            df,
            x=num_cols[0],
            y=num_cols[1],
            title=f"Trend of {num_cols[1]} vs {num_cols[0]}",
            markers=True
        )

        fig.update_layout(
            template="plotly_dark",
            margin=dict(l=20, r=20, t=60, b=20),
            height=450,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("Not enough numeric columns to generate trends.")

    st.markdown("---")

    # --- Data Preview ---
    st.subheader("📄 Dataset Preview")
    st.dataframe(df, use_container_width=True)

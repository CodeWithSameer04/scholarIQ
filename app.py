import streamlit as st
from auth import ensure_login
from dashboard import dashboard
from data_tools import data_tools
from explorer import explorer
from prediction import prediction
from report_gen import report_generator
from utils import load_csv

st.set_page_config(page_title="Lumina BI", layout="wide")

ensure_login()

st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Dashboard", "Data Tools", "Explorer", "Prediction", "Reports"])

# --- Persistent CSV History ---
uploaded_file = st.sidebar.file_uploader("Upload CSV", type="csv")

# If new file uploaded -> load + store
if uploaded_file:
    df = load_csv(uploaded_file)
    st.session_state["last_df"] = df

# If no new upload -> reuse previous CSV
elif "last_df" in st.session_state:
    df = st.session_state["last_df"]

# If nothing exists yet
else:
    df = None

if page == "Dashboard":
    dashboard(df)
elif page == "Data Tools":
    data_tools(df)
elif page == "Explorer":
    explorer(df)
elif page == "Prediction":
    prediction(df)
elif page == "Reports":
    report_generator(df)

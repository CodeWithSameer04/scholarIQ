import streamlit as st
import time

FAKE_CLIENT_ID = "1234567890-fakeclientid.apps.googleusercontent.com"
FAKE_CLIENT_SECRET = "FAKESECRETKEY1234567890"

def login_screen():
    st.title("🔐 ScholarIQ Login")
    st.write("Choose your login method")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🔵 Sign in with Google (Fake OAuth)"):
            with st.spinner("Contacting Google..."):
                time.sleep(1.5)
            st.session_state["user"] = {
                "name": "Google User",
                "email": "user@gmail.com",
                "auth": "google"
            }
            st.success("Logged in as Google User")
            st.rerun()  # UPDATED

    with col2:
        if st.button("🟢 Continue as Guest"):
            st.session_state["user"] = {
                "name": "Guest",
                "email": "guest@local",
                "auth": "guest"
            }
            st.success("Logged in as Guest")
            st.rerun()  # UPDATED


def ensure_login():
    if "user" not in st.session_state:
        login_screen()
        st.stop()

import streamlit as st

def data_tools(df):
    st.title("🧹 Data Tools")

    if df is None:
        st.warning("Upload a dataset first")
        return

    if st.button("Clean Dataset"):
        df.fillna(0, inplace=True)
        df.columns = [c.strip().replace(" ", "_") for c in df.columns]
        st.success("Dataset cleaned successfully")

    st.dataframe(df)

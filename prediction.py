import streamlit as st
import numpy as np
import plotly.express as px
from sklearn.linear_model import LinearRegression

def prediction(df):
    st.title("📈 Student Score Prediction")

    if df is None or "Marks" not in df.columns:
        st.warning("Dataset must include a 'Marks' column.")
        return

    df["ID"] = np.arange(len(df))
    X = df[["ID"]]
    y = df["Marks"]

    model = LinearRegression()
    model.fit(X, y)

    next_id = [[len(df)]]
    predicted = model.predict(next_id)[0]

    st.metric("Predicted Next Score", round(predicted, 2))

    df["Predicted"] = model.predict(X)

    fig = px.line(df, x="ID", y=["Marks", "Predicted"], title="Score Trend")
    st.plotly_chart(fig)

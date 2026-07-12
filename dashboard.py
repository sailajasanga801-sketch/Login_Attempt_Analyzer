import streamlit as st
import pandas as pd

st.title("🔐 Login Attempt Analyzer Dashboard")

data = pd.read_csv("login_logs.csv")

total = len(data)
success = len(data[data["Status"] == "Success"])
failed = len(data[data["Status"] == "Failed"])

st.metric("Total Login Attempts", total)
st.metric("Successful Logins", success)
st.metric("Failed Logins", failed)

st.subheader("Login Records")
st.dataframe(data)

st.subheader("Login Status")
status = data["Status"].value_counts()
st.bar_chart(status)

st.subheader("Failed Users")
failed_users = data[data["Status"] == "Failed"]["Username"].value_counts()
st.bar_chart(failed_users)
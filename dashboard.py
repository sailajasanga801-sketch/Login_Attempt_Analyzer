import streamlit as st
import pandas as pd

EMAIL = "admin@gmail.com"
PASSWORD = "admin123"

st.title("🔐 Login Attempt Analyzer")

email = st.text_input("Email")
password = st.text_input("Password", type="password")

if st.button("Login"):
    if email == EMAIL and password == PASSWORD:
        st.success("Login Successful!")

        data = pd.read_csv("login_logs.csv")

        total = len(data)
        success = len(data[data["Status"] == "Success"])
        failed = len(data[data["Status"] == "Failed"])

        st.title("📊 Dashboard")

        col1, col2, col3 = st.columns(3)
        col1.metric("Total Logins", total)
        col2.metric("Successful", success)
        col3.metric("Failed", failed)

        st.subheader("Login Records")
        st.dataframe(data)

        st.subheader("Login Status")
        st.bar_chart(data["Status"].value_counts())

        st.subheader("Failed Users")
        failed_users = data[data["Status"] == "Failed"]["Username"].value_counts()
        st.bar_chart(failed_users)

    else:
        st.error("Invalid Email or Password")

st.markdown("---")
st.markdown("### Login Credentials")
st.code("Email: admin@gmail.com\nPassword: admin123")

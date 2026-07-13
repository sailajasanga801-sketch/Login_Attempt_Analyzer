import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Login Attempt Analyzer", page_icon="🔐", layout="wide")

EMAIL = "admin@gmail.com"
PASSWORD = "admin123"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------------- LOGIN PAGE ---------------- #

if not st.session_state.logged_in:

    st.title("🔐 Login Attempt Analyzer")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if email == EMAIL and password == PASSWORD:
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("❌ Invalid Email or Password")

    st.markdown("---")
    st.subheader("Demo Login Credentials")
    st.code("""
Email : admin@gmail.com
Password : admin123
""")

# ---------------- DASHBOARD ---------------- #

else:

    data = pd.read_csv("login_logs.csv")

    st.title("📊 Login Attempt Analyzer Dashboard")

    total = len(data)
    success = len(data[data["Status"] == "Success"])
    failed = len(data[data["Status"] == "Failed"])

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Logins", total)
    c2.metric("Successful", success)
    c3.metric("Failed", failed)

    st.markdown("---")

    # Search
    search = st.text_input("🔍 Search Username")

    # Filter
    status_filter = st.selectbox(
        "📂 Filter by Status",
        ["All", "Success", "Failed"]
    )

    filtered_data = data.copy()

    if search:
        filtered_data = filtered_data[
            filtered_data["Username"].str.contains(search, case=False, na=False)
        ]

    if status_filter != "All":
        filtered_data = filtered_data[
            filtered_data["Status"] == status_filter
        ]

    st.subheader("📋 Login Records")
    st.dataframe(filtered_data, use_container_width=True)

    # Bar Chart
    st.subheader("📊 Login Status")

    st.bar_chart(data["Status"].value_counts())

    # Pie Chart
    st.subheader("🥧 Login Status Distribution")

    fig, ax = plt.subplots(figsize=(5,5))

    data["Status"].value_counts().plot(
        kind="pie",
        autopct="%1.1f%%",
        startangle=90,
        ax=ax
    )

    ax.set_ylabel("")
    st.pyplot(fig)

    # Failed Users
    st.subheader("❌ Failed Users")

    failed_users = data[data["Status"] == "Failed"]["Username"].value_counts()

    if len(failed_users) > 0:
        st.bar_chart(failed_users)

    # Suspicious Login Detection
    st.subheader("🚨 Suspicious Login Detection")

    suspicious = (
        data[data["Status"] == "Failed"]
        .groupby("Username")
        .size()
        .reset_index(name="Failed Attempts")
    )

    suspicious = suspicious[suspicious["Failed Attempts"] >= 3]

    if suspicious.empty:
        st.success("✅ No suspicious users detected.")
    else:
        st.dataframe(suspicious, use_container_width=True)
        st.warning("⚠️ Users with 3 or more failed login attempts detected.")

    # Logout
    if st.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.rerun()
        

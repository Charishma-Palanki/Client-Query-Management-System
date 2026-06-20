
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Client Query Management System",
    layout="wide"
)

st.title("Client Query Management System")

menu = st.sidebar.selectbox(
    "Menu",
    ["Login", "Client Page", "Support Dashboard"]
)

# LOGIN PAGE
if menu == "Login":

    st.header("Login Page")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    role = st.selectbox(
        "Role",
        ["Client", "Support"]
    )

    if st.button("Login"):

        if username and password:
            st.success(f"Welcome {username} ({role})")
        else:
            st.error("Please enter username and password")

# CLIENT PAGE
elif menu == "Client Page":

    st.header("Submit Query")

    email = st.text_input("Email Address")
    mobile = st.text_input("Mobile Number")
    heading = st.text_input("Query Heading")
    description = st.text_area("Query Description")

    if st.button("Submit Query"):

        if not email:
            st.error("Email is required")

        elif not mobile:
            st.error("Mobile Number is required")

        elif not heading:
            st.error("Query Heading is required")

        elif not description:
            st.error("Query Description is required")

        else:
            st.success("Query Submitted Successfully")

# SUPPORT DASHBOARD
elif menu == "Support Dashboard":

    st.header("Support Dashboard")

    data = {
        "Query ID": [1, 2, 3],
        "Client": ["John", "Alice", "David"],
        "Query Heading": [
            "Payment Issue",
            "Login Problem",
            "Account Update"
        ],
        "Status": [
            "Open",
            "Closed",
            "Open"
        ]
    }

    df = pd.DataFrame(data)

    st.metric("Total Queries", len(df))
    st.metric("Open Queries", len(df[df["Status"] == "Open"]))
    st.metric("Closed Queries", len(df[df["Status"] == "Closed"]))

    st.subheader("Query Records")
    st.dataframe(df)

import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Client Query Management System",
    layout="wide"
)

st.title("Client Query Management System")

# ---------------- SESSION STATE ----------------
if "page" not in st.session_state:
    st.session_state.page = "Login"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "role" not in st.session_state:
    st.session_state.role = None

if "username" not in st.session_state:
    st.session_state.username = ""


page = st.session_state.page


# ================= LOGIN PAGE =================
if page == "Login":

    st.header("Login Page")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    role = st.selectbox("Role", ["Client", "Support"])

    if st.button("Login"):

        if username and password:

            st.session_state.logged_in = True
            st.session_state.username = username
            st.session_state.role = role

            # 👉 AUTO REDIRECT
            if role == "Client":
                st.session_state.page = "Client Page"
            else:
                st.session_state.page = "Support Dashboard"

            st.rerun()

        else:
            st.error("Please enter username and password")


# ================= CLIENT PAGE =================
elif page == "Client Page":

    st.header("Submit Query")

    if st.button("Logout"):
        st.session_state.page = "Login"
        st.session_state.logged_in = False
        st.rerun()

    email = st.text_input("Email Address")
    mobile = st.text_input("Mobile Number")
    heading = st.text_input("Query Heading")
    description = st.text_area("Query Description")

    if st.button("Submit Query"):

        if email and mobile and heading and description:
            st.success("Query Submitted Successfully")
        else:
            st.error("Please fill all fields")


# ================= SUPPORT DASHBOARD =================
elif page == "Support Dashboard":

    st.header("Support Dashboard")

    if st.button("Logout"):
        st.session_state.page = "Login"
        st.session_state.logged_in = False
        st.rerun()

    st.metric("Total Queries", 3)
    st.metric("Open Queries", 2)
    st.metric("Closed Queries", 1)

    st.subheader("Query Records")

    st.dataframe({
        "Query ID": [1, 2, 3],
        "Client": ["John", "Alice", "David"],
        "Status": ["Open", "Closed", "Open"]
    })
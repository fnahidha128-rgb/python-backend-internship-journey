import requests
import streamlit as st


# --------------------------------
# Page Configuration
# --------------------------------
st.set_page_config(
    page_title="Login App",
    page_icon="🔐"
)

# --------------------------------
# Session State Initialization
# --------------------------------
if "token" not in st.session_state:
    st.session_state["token"] = None

if "email" not in st.session_state:
    st.session_state["email"] = None


# --------------------------------
# Dashboard
# --------------------------------
def show_dashboard():

    st.title("Dashboard")

    st.success(
        f"Welcome {st.session_state['email']}"
    )

    if st.button("Logout"):

        st.session_state["token"] = None
        st.session_state["email"] = None

        st.rerun()


# --------------------------------
# Login Page
# --------------------------------
def show_login():

    st.title("Login Page")

    with st.form("login_form"):

        email = st.text_input(
            "Email"
        )

        password = st.text_input(
            "Password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Login"
        )

    if submitted:

        try:

            response = requests.post(
                "http://127.0.0.1:8000/auth/login",
                json={
                    "email": email,
                    "password": password
                }
            )

            if response.status_code == 200:

                data = response.json()

                st.session_state["token"] = data["token"]
                st.session_state["email"] = email

                st.success(
                    "Login successful!"
                )

                st.rerun()

            else:

                error_message = response.json()["detail"]

                st.error(
                    error_message
                )

        except requests.exceptions.ConnectionError:

            st.error(
                "FastAPI server is not running."
            )


# --------------------------------
# Routing
# --------------------------------
if st.session_state["token"]:

    show_dashboard()

else:

    show_login()
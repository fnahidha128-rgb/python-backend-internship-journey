import streamlit as st

# -----------------------------------
# Page Configuration
# -----------------------------------
st.set_page_config(
    page_title="Registration Form",
    page_icon="📝"
)

# -----------------------------------
# Title
# -----------------------------------
st.title("📝 Student Registration Form")
st.write(
    "Fill out the form below and click Submit."
)

# -----------------------------------
# Registration Form
# -----------------------------------
with st.form("registration_form"):

    name = st.text_input(
        "Name"
    )

    email = st.text_input(
        "Email"
    )

    age = st.number_input(
        "Age",
        min_value=0,
        step=1
    )

    submitted = st.form_submit_button(
        "Submit"
    )

# -----------------------------------
# Validation
# -----------------------------------
if submitted:

    if not name.strip():

        st.error(
            "Name cannot be empty."
        )

    elif "@" not in email:

        st.error(
            "Please enter a valid email address."
        )

    elif age <= 0:

        st.error(
            "Age must be greater than 0."
        )

    else:

        st.success(
            "Registration successful!"
        )

        st.divider()

        st.subheader(
            "Submitted Details"
        )

        col1, col2 = st.columns(2)

        with col1:

            st.write("**Name**")
            st.write(name)

            st.write("**Age**")
            st.write(age)

        with col2:

            st.write("**Email**")
            st.write(email)
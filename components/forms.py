import streamlit as st

# components/forms.py
# Reusable form components for user input.

def eligibility_form():
    """
    Renders a form to check user eligibility for financing.
    """
    with st.form("eligibility_form"):
        st.subheader("Financing Eligibility Check")
        name = st.text_input("Full Name")
        income = st.number_input("Annual Income ($)", min_value=0)
        treatment_type = st.selectbox("Treatment Type", ["Surgery", "Oncology", "Rehabilitation"])
        submitted = st.form_submit_button("Check Eligibility")
        
        if submitted:
            return {"name": name, "income": income, "treatment_type": treatment_type}
    return None

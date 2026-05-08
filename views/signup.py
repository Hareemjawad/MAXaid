import streamlit as st
from services.auth_service import signup_user

# pages/signup.py
# Lightweight signup view for MAXaid.

def show_signup():
    """
    Renders the signup form.
    """
    st.markdown("<div class='centered-container' style='max-width: 400px;'>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center;'>Join MAXaid</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #6B7280;'>Create your account to start your healthcare journey.</p>", unsafe_allow_html=True)
    
    with st.form("signup_form"):
        username = st.text_input("Username")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        submitted = st.form_submit_button("Create Account", use_container_width=True)
        
        if submitted:
            if not username or not email or not password:
                st.error("All fields are required.")
            elif password != confirm_password:
                st.error("Passwords do not match.")
            elif len(password) < 6:
                st.error("Password must be at least 6 characters.")
            else:
                success, message = signup_user(username, email, password)
                if success:
                    st.success(message)
                    st.session_state.current_page = "Login"
                    st.rerun()
                else:
                    st.error(message)
    
    st.markdown("<p style='text-align: center;'>Already have an account? </p>", unsafe_allow_html=True)
    if st.button("Back to Login", use_container_width=True):
        st.session_state.current_page = "Login"
        st.rerun()
    
    st.markdown("</div>", unsafe_allow_html=True)

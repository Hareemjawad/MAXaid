import streamlit as st
import os
import base64
from services.auth_service import login_user

# views/login.py
# Branded Login Page for MAXaid - with perfectly centered flexbox logo.

def get_base64_image(image_path):
    """Converts an image to a base64 string for embedding in HTML."""
    if os.path.exists(image_path):
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    return None

def show_login():
    """
    Renders the secure login interface with perfectly centered branding.
    """
    st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)
    
    # Use a single column for maximum control over centering
    _, col2, _ = st.columns([1, 1.8, 1])
    
    with col2:
        # 1. Perfectly Centered Flexbox Logo
        logo_path = "assets/logo.png"
        logo_base64 = get_base64_image(logo_path)
        
        if logo_base64:
            st.markdown(f"""
                <div style="display: flex; justify-content: center; align-items: center; width: 100%; margin-bottom: 30px;">
                    <img src="data:image/png;base64,{logo_base64}" style="width: 240px; height: auto;">
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("<h1 class='text-gradient' style='text-align: center;'>MAXaid</h1>", unsafe_allow_html=True)
            st.markdown("<p style='text-align: center; color: #6B7280;'>Secure Healthcare Financing</p>", unsafe_allow_html=True)
        
        st.markdown("<div class='mx-card' style='margin-top: 0;'>", unsafe_allow_html=True)
        st.subheader("Login to your account")
        
        email = st.text_input("Email Address", placeholder="e.g. user@example.com")
        password = st.text_input("Password", type="password", placeholder="••••••••")
        
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Login 🔓", use_container_width=True):
            if email and password:
                success, msg = login_user(email, password)
                if success:
                    st.success("Welcome back!")
                    st.rerun()
                else:
                    st.error(msg)
            else:
                st.warning("Please fill in all fields.")
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("<p style='text-align: center; margin-top: 25px; color: #1F2937;'>Don't have an account?</p>", unsafe_allow_html=True)
        if st.button("Create New Account ✨", use_container_width=True):
            st.session_state.current_page = "Signup"
            st.rerun()

import streamlit as st
import os
import sys
import base64
from dotenv import load_dotenv

# Ensure the root directory is in the path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import internal modules from the views directory
try:
    from services.auth_service import init_db
    from components.navbar import sidebar_nav
    from views.dashboard import show_dashboard
    from views.eligibility import show_eligibility
    from views.recommendations import show_recommendations
    from views.hospitals import show_hospitals
    from views.login import show_login
    from views.signup import show_signup
    from views.checkout import show_checkout
except ImportError as e:
    st.error(f"Critical System Error: Missing module {str(e)}")
    st.stop()

# Load environment configurations
load_dotenv()

def get_base64_image(image_path):
    """Converts an image to a base64 string for embedding in HTML."""
    if os.path.exists(image_path):
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    return None

def initialize_session_state():
    """Ensures all required session state variables are initialized."""
    defaults = {
        'authenticated': False,
        'user': None,
        'current_page': "Dashboard",
        'checkout_step': 1,
        'user_profile': {
            'income': 150000,
            'expenses': 80000,
            'treatment_name': "Heart Bypass Surgery",
            'treatment_cost': 1200000,
            'affordability_score': 84,
            'urgency': "Medium",
            'preferred_tenure': 24,
            'plan_name': "Meezan Shariah Finance",
            'emi': 45000,
            'provider': "Meezan Bank"
        },
        'selected_hospital': "Aga Khan University Hospital"
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

def main():
    initialize_session_state()
    init_db()

    st.set_page_config(
        page_title="MAXaid | Smart Healthcare Financing",
        page_icon="🏥",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # 1. Global Styling Injection
    style_path = "assets/styles.css"
    if os.path.exists(style_path):
        with open(style_path, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    # 2. Routing Engine
    if not st.session_state.authenticated:
        if st.session_state.current_page not in ["Login", "Signup"]:
            st.session_state.current_page = "Login"
        
        if st.session_state.current_page == "Login":
            show_login()
        else:
            show_signup()
    else:
        # Authenticated Session
        try:
            sidebar_nav()

            # Main Application Container
            st.markdown("<div class='centered-container'>", unsafe_allow_html=True)
            
            # 3. Custom Flexbox App Header
            logo_path = "assets/logo.png"
            logo_base64 = get_base64_image(logo_path)
            
            header_html = f"""
            <div style="
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                text-align: center;
                margin: 40px 0 20px 0;
                width: 100%;
            ">
            """
            
            if logo_base64:
                header_html += f'<img src="data:image/png;base64,{logo_base64}" style="width: 280px; height: auto; margin-bottom: 25px;">'
            else:
                header_html += '<h1 class="text-gradient" style="margin: 0; font-size: 3rem;">MAXaid</h1>'
                
            header_html += f"""
                <p style="
                    color: #1F2937;
                    font-size: 1.2rem;
                    margin: 0;
                    font-weight: 500;
                ">
                    Welcome! You are using <span style="font-weight: 600; color: #5B4B8A;">MAXaid</span>
                </p>
            </div>
            """
            
            st.markdown(header_html, unsafe_allow_html=True)
            st.divider()

            # 4. Page Dispatcher
            pages = {
                "Dashboard": show_dashboard,
                "Eligibility Check": show_eligibility,
                "Recommendations": show_recommendations,
                "Nearby Hospitals": show_hospitals,
                "Financing Checkout": show_checkout
            }
            
            page_func = pages.get(st.session_state.current_page, show_dashboard)
            page_func()

            st.markdown("</div>", unsafe_allow_html=True)
            
        except Exception as e:
            st.error(f"Application Error: {str(e)}")
            if st.button("Reset Session"):
                st.session_state.clear()
                st.rerun()

if __name__ == "__main__":
    main()

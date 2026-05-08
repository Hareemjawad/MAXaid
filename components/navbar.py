import streamlit as st
import os

# components/navbar.py
# Refined sidebar navigation for MAXaid with Centered Sized Logo.

def sidebar_nav():
    """
    Renders the primary navigation menu with a perfectly centered logo.
    """
    # 1. Centered Sidebar Logo
    logo_path = "assets/logo.png"
    if os.path.exists(logo_path):
        # We use a container approach for sidebar centering
        st.sidebar.markdown("<div style='text-align: center;'>", unsafe_allow_html=True)
        col1, col2, col3 = st.sidebar.columns([0.2, 1, 0.2])
        with col2:
            st.image(logo_path, width=150)
        st.sidebar.markdown("</div>", unsafe_allow_html=True)
    else:
        st.sidebar.markdown("""
        <div style='text-align: center; padding: 10px 0;'>
            <h2 style='color: #9B86BD; margin: 0;'>MAXaid</h2>
            <p style='color: #6B7280; font-size: 0.8rem; margin: 0;'>Smart Health Finance</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.sidebar.divider()
    
    # 2. Navigation Pages
    pages = {
        "Dashboard": "🏠",
        "Eligibility Check": "⚖️",
        "Recommendations": "💡",
        "Nearby Hospitals": "🏨",
        "Financing Checkout": "💳"
    }

    st.sidebar.markdown("<p style='font-size: 0.8rem; color: #6B7280; font-weight: 600; text-transform: uppercase; margin-bottom: 10px;'>Main Menu</p>", unsafe_allow_html=True)

    for page_name, icon in pages.items():
        is_active = st.session_state.current_page == page_name
        label = f"{icon} {page_name}"
        if st.sidebar.button(label, key=f"nav_{page_name}", use_container_width=True, type="secondary" if not is_active else "primary"):
            st.session_state.current_page = page_name
            st.rerun()

    # 3. Sidebar Footer
    st.sidebar.divider()
    if st.sidebar.button("🔓 Logout", use_container_width=True):
        from services.auth_service import logout_user
        logout_user()

    st.sidebar.markdown("""
    <div style="text-align: center; color: #9CA3AF; font-size: 0.75rem; margin-top: 20px;">
        MAXaid v1.0.2<br>
        © 2026 Smart Healthcare
    </div>
    """, unsafe_allow_html=True)

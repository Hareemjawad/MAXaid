import streamlit as st
import pandas as pd
from components.charts import emi_projection_chart, affordability_gauge, affordability_trend_chart, financing_usage_pie
from components.cards import info_card
from utils.helpers import format_currency

# views/dashboard.py
# Dynamic Dashboard Hub for MAXaid - Pakistan Localized.

def show_dashboard():
    """
    Renders the professional dashboard with clear directions for user input.
    """
    # Use session state or defaults
    profile = st.session_state.get('user_profile', {})
    
    # 0. User Input Guidance (The "Where do I input?" fix)
    if 'eligibility_calculated' not in st.session_state or not st.session_state.eligibility_calculated:
        st.warning("👋 **Welcome to MAXaid!** To see your personalized health-finance analytics, please enter your details in the **Eligibility Check** section.")
        if st.button("Go to Eligibility Check ➡️", type="primary"):
            st.session_state.current_page = "Eligibility Check"
            st.rerun()
        st.divider()
    
    st.title("🚀 Health Portfolio Dashboard")
    st.write(f"Real-time analysis for: **{profile.get('treatment_name', 'Select a treatment')}**")

    # 1. Top KPI Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        disposable = profile.get('income', 0) - profile.get('expenses', 0)
        st.markdown(f"""
        <div class="mx-metric-card">
            <div class="mx-metric-label">Disposable Income</div>
            <div class="mx-metric-value">{format_currency(disposable)}</div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown(f"""
        <div class="mx-metric-card" style="background: #776BBE;">
            <div class="mx-metric-label">Treatment Cost</div>
            <div class="mx-metric-value">{format_currency(profile.get('treatment_cost', 0))}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="mx-metric-card" style="background: #5B4B8A;">
            <div class="mx-metric-label">Monthly EMI</div>
            <div class="mx-metric-value">{format_currency(profile.get('emi', 0))}</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="mx-metric-card" style="background: #9B86BD;">
            <div class="mx-metric-label">Affordability</div>
            <div class="mx-metric-value">{profile.get('affordability_score', 0)}%</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    # 2. Main Analytics Section
    left_col, right_col = st.columns([1.2, 1])

    with left_col:
        st.subheader("📈 Financial Trajectory")
        affordability_trend_chart()
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.subheader("⚖️ EMI Distribution")
        emi_projection_chart()

    with right_col:
        st.subheader("🎯 Affordability Score")
        affordability_gauge(profile.get('affordability_score', 0))
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.subheader("🏛️ Partner Utilization")
        financing_usage_pie()

    st.divider()

    # 3. Recent History Section
    st.subheader("📜 Recent Activities")
    history_data = {
        "Date": ["2026-05-07", "2026-04-15", "2026-01-10"],
        "Activity": [f"Analysis: {profile.get('treatment_name')}", "Eligibility Calculated", "Account Setup"],
        "Hospital": [st.session_state.get('selected_hospital', 'N/A'), "Indus Hospital", "N/A"],
        "Status": ["Verified", "Completed", "Done"],
        "Amount": [format_currency(profile.get('treatment_cost', 0)), format_currency(45000), "N/A"]
    }
    df_history = pd.DataFrame(history_data)
    st.dataframe(df_history, use_container_width=True, hide_index=True)

    st.info(f"💡 You can update your income and treatment selection anytime in the **Eligibility Check** tab.")

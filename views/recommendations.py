import streamlit as st
import time
from services.ai_service import generate_medical_finance_advice
from components.cards import ai_recommendation_card, insight_card

# pages/recommendations.py
# AI-Powered Recommendations View for MAXaid.

def show_recommendations():
    """
    Renders the personalized AI recommendations view.
    """
    st.title("💡 AI Smart Recommendations")
    st.write("Get professional, AI-driven medical and financial insights tailored to your profile.")

    # 1. Profile Summary (In a real app, this would come from session state or DB)
    st.markdown("<div class='mx-card'>", unsafe_allow_html=True)
    st.subheader("Your Current Profile")
    
    # Check if we have data from the eligibility page (mocking it if not)
    # In a production app, we would persist this in the database or session_state
    
    col1, col2, col3 = st.columns(3)
    with col1:
        income = st.number_input("Monthly Income ($)", value=5500, disabled=False)
        treatment = st.selectbox("Current Procedure", ["Knee Replacement", "LASIK Eye Surgery", "Cardiology Bypass"])
    with col2:
        expenses = st.number_input("Monthly Expenses ($)", value=3200, disabled=False)
        score = st.slider("Affordability Score", 0, 100, 72)
    with col3:
        plan = st.selectbox("Active Financing Plan", ["CareCredit Basic", "HealthPlus Easy", "MediLoan Flex"])
        emi = st.number_input("Estimated EMI ($)", value=450)
    
    st.markdown("</div>", unsafe_allow_html=True)

    # 2. Trigger AI Analysis
    st.spacer = st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("✨ Generate Smart Analysis", use_container_width=True):
        user_profile = {
            "income": income,
            "expenses": expenses,
            "treatment_name": treatment,
            "treatment_cost": 15000 if "Knee" in treatment else 4000 if "LASIK" in treatment else 45000,
            "affordability_score": score,
            "plan_name": plan,
            "emi": emi
        }
        
        with st.status("AI is analyzing your profile...", expanded=True) as status:
            st.write("Cross-referencing medical costs...")
            time.sleep(1)
            st.write("Evaluating financial sustainability...")
            time.sleep(1)
            st.write("Generating personalized advice...")
            
            result = generate_medical_finance_advice(user_profile)
            
            if result['status'] == "success":
                status.update(label="Analysis Complete!", state="complete", expanded=False)
                ai_recommendation_card("MAXaid Intelligence Analysis", result['content'])
            elif result['status'] == "fallback":
                status.update(label="System Offline - Showing Quick Analysis", state="complete", expanded=False)
                st.warning("Advanced AI analysis is currently offline. Showing pre-calculated insights.")
                ai_recommendation_card("System Quick Analysis", result['content'])
            else:
                status.update(label="Analysis Failed", state="error", expanded=False)
                st.error(result['message'])

    # 3. Static Smart Tips
    st.divider()
    st.subheader("General Insights")
    colA, colB = st.columns(2)
    with colA:
        insight_card(
            title="Tax Benefits",
            content="Medical expenses exceeding 7.5% of your adjusted gross income may be tax-deductible. Keep all your MAXaid receipts.",
            icon="📑"
        )
    with colB:
        insight_card(
            title="Insurance Optimization",
            content="Always verify if your current plan covers the 'facility fee' as this can be 30% of the total cost.",
            icon="🛡️"
        )

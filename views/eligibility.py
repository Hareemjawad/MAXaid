import streamlit as st
import time
from utils.helpers import load_data, format_currency
from services.finance_engine import (
    calculate_affordability_score, 
    calculate_emi, 
    get_risk_profile, 
    evaluate_eligibility,
    recommend_best_plan
)
from components.charts import affordability_gauge
from components.cards import insight_card, score_card

# views/eligibility.py
# Affordability and Eligibility Engine View for MAXaid - Pakistan Localized.

def show_eligibility():
    """
    Renders the financing eligibility and affordability engine with user inputs.
    """
    st.title("⚖️ Affordability & Eligibility Engine")
    st.write("Calculate your capacity and discover the best healthcare financing plans in Pakistan.")

    # 1. User Input Form
    with st.expander("📝 Enter Your Financial Details", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            income = st.number_input("Monthly Income (PKR)", min_value=0, value=150000, step=5000)
            expenses = st.number_input("Monthly Expenses (PKR)", min_value=0, value=80000, step=5000)
            preferred_tenure = st.slider("Preferred Tenure (Months)", 6, 60, 24)
        
        with col2:
            treatments_df = load_data("data/treatments.csv")
            treatment_names = treatments_df['name'].tolist() if not treatments_df.empty else ["No Data"]
            selected_treatment = st.selectbox("Select Treatment Type", treatment_names)
            urgency = st.select_slider("Urgency Level", options=["Low", "Medium", "High", "Critical"])
            
            # Get treatment cost
            treatment_row = treatments_df[treatments_df['name'] == selected_treatment]
            treatment_cost = treatment_row['avg_cost_estimate'].values[0] if not treatment_row.empty else 0
            st.info(f"Estimated Cost: {format_currency(treatment_cost)}")

    if st.button("🚀 Calculate Eligibility", use_container_width=True):
        st.session_state.eligibility_calculated = True
        with st.spinner("Analyzing financial data for Pakistan market..."):
            time.sleep(1.5) # Simulate processing
            
            # Calculations
            score = calculate_affordability_score(income, expenses)
            risk_level, risk_desc = get_risk_profile(score)
            
            # Get plans and recommend
            plans_df = load_data("data/financing_plans.csv")
            best_plan = recommend_best_plan(treatment_cost, plans_df, preferred_tenure)
            
            # Save to session state for AI and Dashboard
            st.session_state.user_profile = {
                "income": income,
                "expenses": expenses,
                "treatment_name": selected_treatment,
                "treatment_cost": treatment_cost,
                "affordability_score": score,
                "urgency": urgency,
                "preferred_tenure": preferred_tenure,
                "plan_name": best_plan['name'] if best_plan else "None",
                "emi": best_plan['emi'] if best_plan else 0,
                "provider": best_plan['provider'] if best_plan else "N/A"
            }
            
            # 2. Results Layout
            st.divider()
            res_col1, res_col2 = st.columns([1, 1.5])
            
            with res_col1:
                st.subheader("Affordability Score")
                affordability_gauge(score)
                
                risk_color = "#10B981" if risk_level == "Low" else "#F59E0B" if risk_level == "Medium" else "#EF4444"
                st.markdown(f"""
                <div class="mx-card" style="text-align: center; background: {risk_color}20; border: 1px solid {risk_color};">
                    <h4 style="color: {risk_color} !important; margin: 0;">Risk Level: {risk_level}</h4>
                    <p style="font-size: 0.85rem; margin-top: 4px; color: #1F2937;">{risk_desc}</p>
                </div>
                """, unsafe_allow_html=True)

            with res_col2:
                st.subheader("Financing Recommendation")
                if best_plan:
                    st.markdown(f"""
                    <div class="mx-card" style="border-left: 8px solid #9B86BD;">
                        <h3 style="margin-top: 0; color: #1F2937 !important;">{best_plan['name']}</h3>
                        <div style="display: flex; justify-content: space-between; margin: 10px 0;">
                            <span style="color: #6B7280;">Monthly EMI:</span>
                            <span style="font-weight: bold; color: #9B86BD;">{format_currency(best_plan['emi'])}</span>
                        </div>
                        <div style="display: flex; justify-content: space-between; margin: 10px 0;">
                            <span style="color: #6B7280;">Interest Rate:</span>
                            <span style="font-weight: bold; color: #1F2937;">{best_plan['interest_rate']*100}% p.a.</span>
                        </div>
                        <div style="display: flex; justify-content: space-between; margin: 10px 0;">
                            <span style="color: #6B7280;">Total Repayment:</span>
                            <span style="font-weight: bold; color: #1F2937;">{format_currency(best_plan['total_repayment'])}</span>
                        </div>
                        <p style="font-size: 0.8rem; color: #6B7280; margin-top: 10px;">Provider: {best_plan['provider']}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    is_eligible, eli_msg = evaluate_eligibility(income, best_plan['emi'], score)
                    if is_eligible:
                        st.success(f"✅ {eli_msg}")
                    else:
                        st.warning(f"⚠️ {eli_msg}")
                else:
                    st.error("No suitable financing plan found. Try increasing the tenure or checking a different treatment.")

            # 3. Action Insight
            st.markdown("<br>", unsafe_allow_html=True)
            insight_card(
                title="Pro Tip for Pakistani Borrowers",
                content="Meezan Shariah Finance often offers lower processing fees for Aga Khan and Indus Hospital patients.",
                icon="💡"
            )

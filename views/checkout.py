import streamlit as st
import time
import pandas as pd
from components.cards import checkout_summary_card
from utils.helpers import format_currency

# views/checkout.py
# Dynamic Financing Checkout Flow for MAXaid - Localized for Pakistan.

def show_checkout():
    """
    Renders the mock financing checkout flow using user-provided data.
    """
    profile = st.session_state.get('user_profile', {})
    hospital = st.session_state.get('selected_hospital', "Aga Khan University Hospital")

    st.title("💳 Financing Checkout")
    st.write("Complete your healthcare financing application in a few simple steps.")

    # Initialize checkout state
    if 'checkout_step' not in st.session_state:
        st.session_state.checkout_step = 1

    # Progress Bar
    step_percent = (st.session_state.checkout_step / 3)
    st.progress(step_percent)
    
    st.markdown("<br>", unsafe_allow_html=True)

    # Step 1: Review Summary
    if st.session_state.checkout_step == 1:
        st.subheader("Step 1: Review Your Plan")
        col1, col2 = st.columns([1.5, 1])
        
        with col1:
            st.markdown(f"""
            <div class='mx-card'>
                <h4>Treatment Details</h4>
                <p style='color: #6B7280;'><b>Procedure:</b> {profile.get('treatment_name', 'N/A')}</p>
                <p style='color: #6B7280;'><b>Hospital:</b> {hospital}</p>
                <p style='color: #6B7280;'><b>Urgency:</b> {profile.get('urgency', 'Medium')}</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.info("💡 Tip: You can change your tenure later, but interest rates may vary based on State Bank guidelines.")

        with col2:
            checkout_summary_card(
                plan_name=profile.get('plan_name', 'Basic Health Plan'),
                total_amount=profile.get('treatment_cost', 0),
                emi=profile.get('emi', 0),
                tenure=profile.get('preferred_tenure', 24),
                provider=profile.get('provider', 'Partner Bank')
            )
        
        if st.button("Confirm & Apply 🚀", use_container_width=True):
            st.session_state.checkout_step = 2
            st.rerun()

    # Step 2: Simulation & Approval
    elif st.session_state.checkout_step == 2:
        st.subheader("Step 2: Processing Your Application")
        
        with st.status("Verifying financial data...", expanded=True) as status:
            time.sleep(1.5)
            st.write(f"Checking credit eligibility with {profile.get('provider')}...")
            time.sleep(1.5)
            st.write(f"Cross-referencing partner agreements with {hospital}...")
            time.sleep(1.5)
            
            status.update(label="Application Approved!", state="complete", expanded=False)
            st.balloons()
            st.session_state.checkout_step = 3
            st.rerun()

    # Step 3: Confirmation
    elif st.session_state.checkout_step == 3:
        st.markdown("<div style='text-align: center;'>", unsafe_allow_html=True)
        st.markdown("<h1 style='color: #10B981;'>Mubarak! 🎉</h1>", unsafe_allow_html=True)
        st.markdown("<h3>Your financing has been approved.</h3>", unsafe_allow_html=True)
        st.markdown("<p style='color: #6B7280;'>Your reference number is <b>#PK-88291-AID</b></p>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.divider()
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            <div class='mx-card' style='border-left: 5px solid #10B981;'>
                <h4>What happens next?</h4>
                <ul style='color: #6B7280; font-size: 0.9rem;'>
                    <li>{hospital} will contact you within 24 hours.</li>
                    <li>The first EMI will be debited next month.</li>
                    <li>Agreement sent to your email and WhatsApp.</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("#### Export Documents")
            # Mock download functionality
            st.download_button(
                label="📄 Download Financing Summary",
                data=f"Hospital: {hospital}\nPlan: {profile.get('plan_name')}\nEMI: {format_currency(profile.get('emi', 0))}\nTenure: {profile.get('preferred_tenure')} Months",
                file_name="MAXaid_Financing_Summary.txt",
                mime="text/plain",
                use_container_width=True
            )
            
            if st.button("Return to Dashboard", use_container_width=True):
                st.session_state.checkout_step = 1
                st.session_state.current_page = "Dashboard"
                st.rerun()

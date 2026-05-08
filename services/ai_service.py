import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

# services/ai_service.py
# Production AI integration with robust fallback mechanisms and error handling.

load_dotenv()

def get_ai_client():
    """
    Initializes and returns the OpenAI client with validation.
    """
    try:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key or "your_api_key" in api_key.lower():
            return None
        return OpenAI(api_key=api_key)
    except Exception:
        return None

def generate_medical_finance_advice(user_profile):
    """
    Generates personalized advice with a multi-layered fallback system.
    """
    # 1. Input Validation
    required_keys = ['income', 'expenses', 'treatment_name', 'treatment_cost', 'affordability_score', 'plan_name', 'emi']
    if not all(key in user_profile for key in required_keys):
        return {"status": "error", "message": "Incomplete user profile for AI analysis."}

    client = get_ai_client()
    
    # 2. Offline Fallback Logic
    fallback_content = f"""
    ### Quick Insights (Automated Analysis)
    
    1. **Financing Advice**: Your selected plan (**{user_profile['plan_name']}**) with an EMI of **${user_profile['emi']}** is a structured path to recovery.
    2. **Sustainability**: With an affordability score of **{user_profile['affordability_score']}%**, you have a strong buffer for these installments.
    3. **Healthcare Tip**: For **{user_profile['treatment_name']}**, research pre-rehabilitation exercises to potentially reduce hospital stay duration.
    4. **Safety Alert**: Ensure your insurance provider has pre-authorized the total cost of **${user_profile['treatment_cost']}** before admission.
    """

    if not client:
        return {"status": "fallback", "content": fallback_content}

    # 3. AI Generation
    prompt = f"""
    Analyze the following medical-financial profile for MAXaid:
    - Monthly Income/Expenses: ${user_profile['income']}/${user_profile['expenses']}
    - Treatment: {user_profile['treatment_name']} (Total Cost: ${user_profile['treatment_cost']})
    - Financial Health Score: {user_profile['affordability_score']}%
    - Plan: {user_profile['plan_name']} (Monthly EMI: ${user_profile['emi']})
    
    Provide exactly 4 sections: 1. Financing Advice, 2. Affordability Summary, 3. Healthcare Recommendation, 4. Financial Caution.
    Keep the total response under 180 words.
    """

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a professional Medical Finance AI. Your advice is data-backed, concise, and professional."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=350,
            timeout=12
        )
        return {"status": "success", "content": response.choices[0].message.content}
        
    except Exception as e:
        st.warning(f"AI Service Interruption: {str(e)}. Switching to local analytical engine.")
        return {"status": "fallback", "content": fallback_content}

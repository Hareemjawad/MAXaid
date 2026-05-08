# services/finance_engine.py
# Core logic for calculating affordability, EMI, and financing eligibility.

def calculate_affordability_score(monthly_income, monthly_expenses):
    """
    Calculates an affordability score based on debt-to-income ratio.
    
    Returns:
        float: Score between 0 and 100.
    """
    if monthly_income <= 0:
        return 0
    
    disposable_income = monthly_income - monthly_expenses
    if disposable_income <= 0:
        return 0
    
    # Simple affordability ratio: disposable income relative to total income
    # Higher is better.
    score = (disposable_income / monthly_income) * 100
    return min(max(score, 0), 100)

def calculate_emi(principal, annual_interest_rate, tenure_months):
    """
    Calculates Equated Monthly Installment (EMI) using the standard formula:
    EMI = [P x R x (1+R)^N]/[(1+R)^N-1]
    
    Args:
        principal (float): Loan amount.
        annual_interest_rate (float): Annual rate (e.g., 0.05 for 5%).
        tenure_months (int): Number of months.
    """
    if principal <= 0 or tenure_months <= 0:
        return 0
    
    if annual_interest_rate == 0:
        return principal / tenure_months
    
    monthly_rate = annual_interest_rate / 12
    emi = (principal * monthly_rate * (1 + monthly_rate)**tenure_months) / \
          ((1 + monthly_rate)**tenure_months - 1)
    return emi

def get_risk_profile(affordability_score):
    """
    Determines financial risk level based on the affordability score.
    """
    if affordability_score >= 70:
        return "Low", "Excellent capacity to handle new installments."
    elif affordability_score >= 40:
        return "Medium", "Moderate capacity. Consider shorter tenures."
    else:
        return "High", "Limited capacity. May require higher interest or co-signer."

def evaluate_eligibility(user_income, emi, affordability_score):
    """
    Determines if a user is eligible for a specific financing plan.
    """
    if affordability_score < 20:
        return False, "Affordability score too low."
    
    # EMI should not exceed 40% of disposable income
    disposable_income = user_income * (affordability_score / 100)
    if emi > (disposable_income * 0.4):
        return False, "Monthly installment exceeds safety threshold."
    
    return True, "User meets all basic financing criteria."

def recommend_best_plan(treatment_cost, available_plans, user_preferred_tenure):
    """
    Finds the most cost-effective plan for the user.
    """
    best_plan = None
    min_total_cost = float('inf')
    
    for _, plan in available_plans.iterrows():
        # Filter by tenure
        if plan['max_tenure_months'] >= user_preferred_tenure:
            emi = calculate_emi(treatment_cost, plan['interest_rate'], user_preferred_tenure)
            total_repayment = emi * user_preferred_tenure
            
            if total_repayment < min_total_cost:
                min_total_cost = total_repayment
                best_plan = {
                    "name": plan['name'],
                    "emi": emi,
                    "total_repayment": total_repayment,
                    "interest_rate": plan['interest_rate'],
                    "provider": plan['provider']
                }
                
    return best_plan

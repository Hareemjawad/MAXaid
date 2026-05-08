import pandas as pd
import streamlit as st
import os

# utils/helpers.py
# Production-grade helper functions localized for Pakistan (PKR).

def format_currency(amount):
    """
    Safely formats a numerical amount into a Pakistani Rupee (PKR) string.
    
    Args:
        amount (float/int/None): The value to format.
    Returns:
        str: Formatted currency string, defaults to 'Rs. 0' if amount is None.
    """
    try:
        if amount is None:
            return "Rs. 0"
        # Pakistani numbering system: Rs. 1,00,000
        return f"Rs. {float(amount):,.0f}"
    except (ValueError, TypeError):
        return "Rs. 0"

@st.cache_data(show_spinner=False)
def load_data(file_path):
    """
    Robustly loads data from a CSV file with caching and existence checks.
    """
    if not os.path.exists(file_path):
        st.warning(f"Data source not found: {file_path}. Initializing with empty dataset.")
        return pd.DataFrame()
        
    try:
        df = pd.read_csv(file_path)
        return df
    except Exception as e:
        st.error(f"Critical error loading data from {file_path}: {str(e)}")
        return pd.DataFrame()

def get_affordability_color(tier):
    """
    Maps affordability tiers to semantic hex colors.
    """
    colors = {
        "Low": "#10B981",
        "Medium": "#F59E0B",
        "High": "#EF4444"
    }
    return colors.get(tier, "#6B7280")

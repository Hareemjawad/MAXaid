import streamlit as st
from utils.helpers import format_currency

# components/cards.py
# Reusable card components for the MAXaid design system.

def info_card(title, content):
    """
    Displays a styled info card using the lavender design system.
    """
    st.markdown(f"""
    <div class="mx-card">
        <h3 style="margin-top: 0;">{title}</h3>
        <p style="color: #6B7280; font-size: 0.95rem;">{content}</p>
    </div>
    """, unsafe_allow_html=True)

def score_card(label, score, description):
    """
    Displays a circular or prominent score card.
    """
    st.markdown(f"""
    <div class="mx-card" style="text-align: center; border-bottom: 4px solid #9B86BD;">
        <p style="text-transform: uppercase; letter-spacing: 1px; font-size: 0.75rem; color: #6B7280; font-weight: 600;">{label}</p>
        <h1 style="color: #9B86BD !important; font-size: 3.5rem; margin: 0.5rem 0;">{score}</h1>
        <p style="font-size: 0.85rem; color: #4B5563;">{description}</p>
    </div>
    """, unsafe_allow_html=True)

def insight_card(title, content, icon="✨"):
    """
    Displays a highlighted insight card with an icon.
    """
    st.markdown(f"""
    <div class="mx-card" style="background: #F3E8FF; border-left: 5px solid #9B86BD;">
        <div style="display: flex; align-items: flex-start; gap: 12px;">
            <span style="font-size: 1.5rem;">{icon}</span>
            <div>
                <h4 style="margin: 0; color: #5B4B8A !important;">{title}</h4>
                <p style="margin: 4px 0 0 0; color: #6B7280; font-size: 0.85rem;">{content}</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def preview_card(title, subtitle, detail, button_label="View Details"):
    """
    Displays a preview card with a subtitle and a call to action.
    """
    st.markdown(f"""
    <div class="mx-card">
        <h4 style="margin: 0;">{title}</h4>
        <p style="color: #9B86BD; font-size: 0.8rem; font-weight: 600; margin: 2px 0 8px 0;">{subtitle}</p>
        <p style="color: #6B7280; font-size: 0.85rem; line-height: 1.4;">{detail}</p>
        <hr style="border: 0; border-top: 1px solid #E5E7EB; margin: 12px 0;">
        <div style="text-align: right;">
            <span style="color: #9B86BD; font-weight: 600; font-size: 0.85rem; cursor: pointer;">{button_label} →</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

def hospital_card(name, city, specialty, rating, affordability="Medium", cost_estimate="$0"):
    """
    Displays a detailed hospital card with specialty and affordability badges.
    """
    tier_color = "#10B981" if affordability == "Low" else "#F59E0B" if affordability == "Medium" else "#EF4444"
    
    st.markdown(f"""
    <div class="mx-card">
        <div style="display: flex; justify-content: space-between; align-items: flex-start;">
            <h4 style="margin: 0;">{name}</h4>
            <span style="background: #E2D1F9; color: #776BBE; padding: 2px 8px; border-radius: 20px; font-size: 0.75rem; font-weight: 600;">⭐ {rating}</span>
        </div>
        <p style="color: #6B7280; font-size: 0.85rem; margin: 4px 0;">📍 {city}</p>
        <div style="margin: 10px 0;">
            <span style="background: #F3E8FF; color: #9B86BD; padding: 4px 10px; border-radius: 8px; font-size: 0.75rem; font-weight: 500;">{specialty}</span>
        </div>
        <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 15px; border-top: 1px solid #F3F4F6; padding-top: 10px;">
            <div>
                <p style="margin: 0; font-size: 0.7rem; color: #9CA3AF; text-transform: uppercase;">Cost Estimate</p>
                <p style="margin: 0; font-weight: 700; color: #2D2D2D;">{cost_estimate}</p>
            </div>
            <div style="text-align: right;">
                <span style="color: {tier_color}; font-size: 0.75rem; font-weight: 700;">● {affordability} Tier</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def ai_recommendation_card(title, content):
    """
    Displays an elegant AI recommendation card with a lavender gradient border.
    """
    st.markdown(f"""
    <div class="mx-card" style="border-top: 5px solid #9B86BD; background: linear-gradient(to bottom right, #FFFFFF, #F8F9FF);">
        <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 15px;">
            <span style="font-size: 1.5rem;">🤖</span>
            <h3 style="margin: 0; color: #5B4B8A !important;">{title}</h3>
        </div>
        <div style="color: #4B5563; line-height: 1.6; font-size: 0.95rem;">
            {content}
        </div>
        <div style="margin-top: 20px; text-align: right;">
            <p style="font-size: 0.75rem; color: #9B86BD; font-weight: 600; margin: 0;">Powered by MAXaid Intelligence</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

def checkout_summary_card(plan_name, total_amount, emi, tenure, provider):
    """
    Displays a detailed summary card for the checkout process.
    """
    st.markdown(f"""
    <div class="mx-card" style="border-top: 4px solid #9B86BD;">
        <h4 style="margin-top: 0; color: #5B4B8A !important;">Financing Summary</h4>
        <div style="margin: 15px 0;">
            <div style="display: flex; justify-content: space-between; margin: 8px 0;">
                <span style="color: #6B7280;">Selected Plan:</span>
                <span style="font-weight: 600;">{plan_name}</span>
            </div>
            <div style="display: flex; justify-content: space-between; margin: 8px 0;">
                <span style="color: #6B7280;">Total Amount:</span>
                <span style="font-weight: 600;">{format_currency(total_amount)}</span>
            </div>
            <div style="display: flex; justify-content: space-between; margin: 8px 0;">
                <span style="color: #6B7280;">Monthly EMI:</span>
                <span style="font-weight: 700; color: #9B86BD;">{format_currency(emi)}</span>
            </div>
            <div style="display: flex; justify-content: space-between; margin: 8px 0;">
                <span style="color: #6B7280;">Tenure:</span>
                <span style="font-weight: 600;">{tenure} Months</span>
            </div>
        </div>
        <div style="background: #F8F9FF; padding: 10px; border-radius: 8px; font-size: 0.8rem; color: #6B7280; text-align: center;">
            Financing provided by <b>{provider}</b>
        </div>
    </div>
    """, unsafe_allow_html=True)

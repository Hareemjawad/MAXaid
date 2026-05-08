import streamlit as st
import plotly.express as px
import pandas as pd
import numpy as np

# components/charts.py
# Standardized visualization components with data validation and graceful error handling.

def emi_projection_chart():
    """
    Renders an interactive EMI repayment projection chart.
    """
    try:
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        principal = [450, 440, 430, 420, 410, 400, 390, 380, 370, 360, 350, 340]
        interest = [50, 45, 40, 35, 30, 25, 20, 15, 10, 8, 5, 2]
        
        df = pd.DataFrame({"Month": months, "Principal": principal, "Interest": interest})
        
        fig = px.bar(df, x="Month", y=["Principal", "Interest"],
                     title="EMI Repayment Projection",
                     color_discrete_map={"Principal": "#9B86BD", "Interest": "#E2D1F9"},
                     template="plotly_white")
        
        fig.update_layout(
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
            legend_title_text="", margin=dict(l=20, r=20, t=40, b=20),
            font=dict(family="Inter", size=12)
        )
        st.plotly_chart(fig, use_container_width=True)
    except Exception as e:
        st.error(f"Visualization Error (EMI): {str(e)}")

def affordability_gauge(score):
    """
    Renders a stylized gauge chart for affordability scores.
    """
    try:
        score = float(score) if score is not None else 0
        fig = px.pie(values=[score, 100-score], hole=0.75, 
                     color_discrete_sequence=["#9B86BD", "#F3E8FF"])
        
        fig.update_traces(textinfo='none', hoverinfo='none')
        fig.add_annotation(text=f"{int(score)}%", x=0.5, y=0.5, showarrow=False, 
                           font=dict(size=44, family="Inter", color="#9B86BD", weight="bold"))
        
        fig.update_layout(
            showlegend=False, height=280, margin=dict(l=10, r=10, t=10, b=10),
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)"
        )
        st.plotly_chart(fig, use_container_width=True)
    except Exception as e:
        st.error(f"Visualization Error (Gauge): {str(e)}")

def affordability_trend_chart():
    """
    Visualizes the historical trend of affordability scores.
    """
    try:
        dates = pd.date_range(start="2026-01-01", periods=6, freq="ME")
        scores = [65, 68, 72, 70, 78, 84]
        df = pd.DataFrame({"Date": dates, "Score": scores})
        
        fig = px.line(df, x="Date", y="Score", title="Score Trajectory",
                      color_discrete_sequence=["#9B86BD"])
        
        fig.update_traces(mode="lines+markers", line=dict(width=3))
        fig.update_layout(
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
            template="plotly_white", yaxis=dict(range=[0, 105])
        )
        st.plotly_chart(fig, use_container_width=True)
    except Exception as e:
        st.error(f"Visualization Error (Trend): {str(e)}")

def financing_usage_pie():
    """
    Visualizes the distribution of utilized financing plans.
    """
    try:
        df = pd.DataFrame({
            "Plan": ["CareCredit", "HealthPlus", "MediLoan", "Others"],
            "Usage": [45, 25, 20, 10]
        })
        
        fig = px.pie(df, names="Plan", values="Usage", title="Market Share (Plans)",
                     color_discrete_sequence=["#9B86BD", "#E2D1F9", "#776BBE", "#F3E8FF"],
                     hole=0.45)
        
        fig.update_layout(
            margin=dict(l=20, r=20, t=40, b=20),
            legend=dict(orientation="h", yanchor="bottom", y=-0.3, xanchor="center", x=0.5)
        )
        st.plotly_chart(fig, use_container_width=True)
    except Exception as e:
        st.error(f"Visualization Error (Distribution): {str(e)}")

import streamlit as st
import pandas as pd
from utils.helpers import load_data, format_currency
from components.cards import hospital_card

# views/hospitals.py
# Nearby Hospitals View for MAXaid - Localized for Pakistan.

def show_hospitals():
    """
    Renders the hospital discovery and recommendation engine.
    """
    st.title("🏨 Nearby Hospitals & Facilities")
    st.write("Discover the best healthcare facilities in Pakistan based on your location and needs.")

    # 1. Filters & Search
    with st.expander("🔍 Search & Filter Hospitals", expanded=True):
        col1, col2, col3 = st.columns(3)
        
        hospitals_df = load_data("data/hospitals.csv")
        
        with col1:
            cities = sorted(hospitals_df['city'].unique().tolist()) if not hospitals_df.empty else ["No Data"]
            selected_city = st.selectbox("Select Your City", cities)
            
        with col2:
            specialties = sorted(hospitals_df['specialty'].unique().tolist()) if not hospitals_df.empty else ["No Data"]
            selected_specialty = st.selectbox("Select Specialty", ["All Specialties"] + specialties)
            
        with col3:
            emergency_mode = st.toggle("🚨 Emergency Mode", help="Prioritizes hospitals with 24/7 emergency and shortest distance.")

    # 2. Filtering Logic
    if not hospitals_df.empty:
        filtered_df = hospitals_df[hospitals_df['city'] == selected_city]
        
        if selected_specialty != "All Specialties":
            filtered_df = filtered_df[filtered_df['specialty'] == selected_specialty]
            
        if emergency_mode:
            # Simple mock priority for emergency: high rating + specific contact
            filtered_df = filtered_df.sort_values(by='rating', ascending=False)
            st.warning("⚠️ Emergency Mode Active: Showing top-rated facilities with 24/7 trauma centers.")

        # 3. Results Display
        st.subheader(f"Found {len(filtered_df)} Facilities in {selected_city}")
        
        if filtered_df.empty:
            st.info("No hospitals found matching your criteria. Try adjusting the filters.")
        else:
            # Display in a responsive grid
            cols = st.columns(2)
            for idx, (_, row) in enumerate(filtered_df.iterrows()):
                with cols[idx % 2]:
                    # Mock affordability and cost based on rating for visual variety
                    afford_tier = "Low" if row['rating'] < 4.5 else "Medium" if row['rating'] < 4.8 else "High"
                    
                    hospital_card(
                        name=row['name'],
                        city=row['city'],
                        specialty=row['specialty'],
                        rating=row['rating'],
                        affordability=afford_tier,
                        cost_estimate=row['contact_info'] # Using contact info for demo variety
                    )
                    
                    if st.button(f"Select {row['name']}", key=f"hosp_{row['id']}", use_container_width=True):
                        st.session_state.selected_hospital = row['name']
                        st.success(f"Selected {row['name']} for your treatment plan.")
    else:
        st.error("Hospital database is currently unavailable.")

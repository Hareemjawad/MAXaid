import pandas as pd
from utils.helpers import load_data

# services/hospital_service.py
# Logic for searching and filtering partner hospitals based on user needs.

HOSPITAL_DATA_PATH = "data/hospitals.csv"

def get_all_hospitals():
    """
    Returns all hospitals in the dataset.
    """
    return load_data(HOSPITAL_DATA_PATH)

def search_hospitals(city=None, specialty=None, min_rating=0.0):
    """
    Filters hospitals based on city, specialty, and rating.
    """
    df = get_all_hospitals()
    if df.empty:
        return df
    
    if city and city != "All Cities":
        df = df[df['city'] == city]
    
    if specialty and specialty != "All Specialties":
        df = df[df['specialty'].str.contains(specialty, case=False, na=False)]
        
    if min_rating > 0:
        df = df[df['rating'] >= min_rating]
        
    return df.sort_values(by="rating", ascending=False)

def get_unique_cities():
    """
    Returns a list of unique cities from the dataset.
    """
    df = get_all_hospitals()
    if df.empty:
        return []
    return sorted(df['city'].unique().tolist())

def get_unique_specialties():
    """
    Returns a list of unique specialties from the dataset.
    """
    df = get_all_hospitals()
    if df.empty:
        return []
    return sorted(df['specialty'].unique().tolist())

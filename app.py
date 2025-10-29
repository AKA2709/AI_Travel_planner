import streamlit as st

from src.core.planner import Travel_Planner
from src.utils import logger
from src.utils.custom_exception import CustomException

st.set_page_config(page_title="Travel Itinerary Planner", layout="wide")
st.title("Travel Itinerary Planner")
st.write("Plan your perfect trip by providing your destination and interests!")


with st.form("travel_form"):
    city =  st.multiselect(
        "Select your destination city:",
        ["Paris", "New York", "Tokyo", "London", "Rome", "Barcelona", "Sydney", "Cape Town"]
    )
    interests = st.multiselect(
        "Select your interests:",
        ["History", "Art", "Nature", "Food", "Adventure", "Relaxation", "Culture", "Shopping"]
    )
    preferences = st.text_area("Any specific preferences or requirements for your trip?", "")

    submitted = st.form_submit_button("Generate Itinerary")

    if submitted:
        if city and interests:
            planner = Travel_Planner()
            planner.set_travel_details(city, interests)
            itinerary = planner.generate_itinerary(preferences)
            st.subheader("Your Travel Itinerary:")
            st.markdown(itinerary)
        else:
            st.error("Please enter a destination city and select at least one interest.")
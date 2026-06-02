import streamlit as st

from traffic_detection import detect_vehicles
from agents import analyze_traffic

st.title("Agentic Traffic Management")

if st.button("Analyze Traffic"):

    vehicles = detect_vehicles()

    result = analyze_traffic(vehicles)

    st.write("Vehicles:", vehicles)

    st.success(result)
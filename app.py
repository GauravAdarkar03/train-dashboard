import streamlit as st
import pandas as pd

api_response = {
    "train_name": "Rajdhani Express",
    "train_number": "12301",
    "route": [
        {"station": "New Delhi",      "arrival": "Source",      "departure": "07:05"},
        {"station": "Kanpur Central", "arrival": "10:10",       "departure": "10:15"},
        {"station": "Allahabad Jn",   "arrival": "12:00",       "departure": "12:10"},
        {"station": "Patna Jn",       "arrival": "16:30",       "departure": "16:40"},
        {"station": "Howrah Jn",      "arrival": "21:30",       "departure": "Destination"},
    ]
}

# --- Task 1: Parse into DataFrame ---
df = pd.DataFrame([
    {
        "Station":   stop["station"],
        "Arrival":   stop["arrival"],
        "Departure": stop["departure"],
    }
    for stop in api_response["route"]
])

# --- Task 2: Streamlit UI ---
st.markdown(f"## {api_response['train_name']}")
st.markdown(f"**Train number:** {api_response['train_number']}")

st.markdown("### Full route")
st.dataframe(df, use_container_width=True)

st.markdown("### Station lookup")
selected = st.selectbox("Select a station", df["Station"])

row = df[df["Station"] == selected].iloc[0]
st.text(f"Arrival:   {row['Arrival']}")
st.text(f"Departure: {row['Departure']}")
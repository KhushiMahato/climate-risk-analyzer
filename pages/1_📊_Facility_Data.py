# pages/1_📊_Facility_Data.py
# -----------------------------------------------------------------
# This page lets the user browse the raw dataset and filter it
# by facility and risk category. This is one of the "interactive"
# parts of the app: the table updates as soon as a filter changes.
# -----------------------------------------------------------------

import streamlit as st

from style import set_page_config, apply_custom_style, show_footer
from data_generator import generate_facility_dataset, get_facility_summary

set_page_config("Facility Data")
apply_custom_style()


@st.cache_data
def load_data():
    return generate_facility_dataset()


facility_data = load_data()
summary = get_facility_summary(facility_data)

st.title("📊 Facility Data Explorer")
st.write("Browse the full dataset, or use the filters below to narrow it down.")

# ---- Filter controls (these make the page interactive) ----
st.subheader("Filters")

col1, col2 = st.columns(2)

with col1:
    facility_options = ["All Facilities"] + sorted(facility_data["facility_name"].unique().tolist())
    selected_facility = st.selectbox("Choose a facility", facility_options)

with col2:
    risk_options = ["All Risk Levels", "Low", "Medium", "High"]
    selected_risk = st.selectbox("Choose a risk level", risk_options)

# ---- Apply the filters chosen above ----
filtered_data = facility_data.copy()

if selected_facility != "All Facilities":
    filtered_data = filtered_data[filtered_data["facility_name"] == selected_facility]

if selected_risk != "All Risk Levels":
    filtered_data = filtered_data[filtered_data["risk_category"] == selected_risk]

st.write(f"Showing **{len(filtered_data)}** rows out of {len(facility_data)} total.")

# ---- Show the filtered table ----
st.dataframe(filtered_data, width='stretch')

# ---- Let the user download what they're looking at ----
csv_data = filtered_data.to_csv(index=False).encode("utf-8")
st.download_button(
    label="⬇️ Download this data as CSV",
    data=csv_data,
    file_name="facility_climate_data.csv",
    mime="text/csv",
)

# ---- Facility-level summary table ----
st.subheader("Facility Summary (Average Values)")
st.write("One row per facility, averaged across all 24 months.")
st.dataframe(summary, width='stretch')

show_footer()

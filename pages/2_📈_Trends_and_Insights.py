# pages/2_📈_Trends_and_Insights.py
# -----------------------------------------------------------------
# This page shows how climate variables change over the 24-month
# period. The user can pick one or more facilities to compare,
# and the chart redraws instantly.
# -----------------------------------------------------------------

import streamlit as st
import plotly.express as px

from style import set_page_config, apply_custom_style, show_footer
from data_generator import generate_facility_dataset

set_page_config("Trends & Insights")
apply_custom_style()


@st.cache_data
def load_data():
    return generate_facility_dataset()


facility_data = load_data()

st.title("📈 Trends & Insights")
st.write("Pick one or more facilities below to compare how their risk factors change over time.")

# ---- Facility multi-select (interactive control) ----
all_facilities = sorted(facility_data["facility_name"].unique().tolist())
selected_facilities = st.multiselect(
    "Choose facilities to compare",
    options=all_facilities,
    default=all_facilities[:3],  # show the first 3 by default
)

# ---- Choose which variable to plot ----
variable_options = {
    "Temperature (°C)": "temperature_c",
    "Air Quality Index": "air_quality_index",
    "Rainfall (mm)": "rainfall_mm",
    "Downtime (hours)": "downtime_hours",
    "Risk Score": "risk_score",
}
selected_variable_label = st.selectbox("Choose what to plot", list(variable_options.keys()))
selected_variable_column = variable_options[selected_variable_label]

if len(selected_facilities) == 0:
    st.warning("Please select at least one facility above to see a chart.")
else:
    chart_data = facility_data[facility_data["facility_name"].isin(selected_facilities)]

    line_chart = px.line(
        chart_data,
        x="month",
        y=selected_variable_column,
        color="facility_name",
        markers=True,
        labels={"month": "Month", selected_variable_column: selected_variable_label, "facility_name": "Facility"},
        title=f"{selected_variable_label} Over 24 Months",
    )
    st.plotly_chart(line_chart, width='stretch')

# ---- A second chart: correlation between two variables ----
st.subheader("Explore Relationships Between Two Variables")
st.write("Pick two variables to see how they relate to each other across all facilities and months.")

col1, col2 = st.columns(2)
with col1:
    x_label = st.selectbox("X-axis variable", list(variable_options.keys()), index=0, key="x_axis")
with col2:
    y_label = st.selectbox("Y-axis variable", list(variable_options.keys()), index=3, key="y_axis")

x_column = variable_options[x_label]
y_column = variable_options[y_label]

scatter_chart = px.scatter(
    facility_data,
    x=x_column,
    y=y_column,
    color="risk_category",
    color_discrete_map={"Low": "#3D7A5C", "Medium": "#B5822A", "High": "#A6423D"},
    labels={x_column: x_label, y_column: y_label},
    title=f"{x_label} vs. {y_label}",
)
st.plotly_chart(scatter_chart, width='stretch')

show_footer()

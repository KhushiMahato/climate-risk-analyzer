# Home.py
# -----------------------------------------------------------------
# This is the FIRST page the user sees when the app starts.
# It gives an overview of the project and the key numbers.
#
# To run the whole app, open a terminal in this folder and type:
#     streamlit run Home.py
# -----------------------------------------------------------------

import streamlit as st
import plotly.express as px

from style import set_page_config, apply_custom_style, show_footer, RISK_COLORS
from data_generator import generate_facility_dataset, get_facility_summary

# ---- Page setup (title, icon, layout) ----
set_page_config("Climate Risk Analyzer - Home")
apply_custom_style()

# ---- Load the data ----
# @st.cache_data means Streamlit only runs this function ONCE and
# re-uses the result, instead of regenerating data on every click.
@st.cache_data
def load_data():
    return generate_facility_dataset()

facility_data = load_data()
summary = get_facility_summary(facility_data)

# ---- Page title ----
st.title("🌎 Climate Risk & Business Impact Analyzer")
st.write(
    "An interactive dashboard that tracks climate and air-quality risk "
    "across 12 manufacturing facilities in India."
)

st.info(
    "📌 **Note:** This dashboard uses a realistic **simulated dataset** "
    "(not live sensor data) so it always runs reliably during a demo. "
    "The data mirrors the structure of the real data sources planned "
    "in the project design (NASA POWER, OpenAQ, World Bank CCKP)."
)

# ---- Key numbers at the top of the page ----
st.subheader("Portfolio Overview")

col1, col2, col3, col4 = st.columns(4)

total_facilities = len(summary)
high_risk_count = (summary["risk_category"] == "High").sum()
avg_score = round(summary["avg_risk_score"].mean(), 1)
avg_temp = round(summary["avg_temperature"].mean(), 1)

col1.metric("Total Facilities", total_facilities)
col2.metric("High-Risk Facilities", high_risk_count)
col3.metric("Average Risk Score", avg_score)
col4.metric("Average Temperature", f"{avg_temp} °C")

# ---- Risk ranking chart ----
st.subheader("Facility Risk Ranking")
st.write("Facilities ranked from highest to lowest average climate risk score.")

bar_chart = px.bar(
    summary,
    x="avg_risk_score",
    y="facility_name",
    color="risk_category",
    color_discrete_map=RISK_COLORS,
    orientation="h",
    labels={"avg_risk_score": "Average Risk Score", "facility_name": "Facility"},
)
bar_chart.update_layout(yaxis={"categoryorder": "total ascending"})
st.plotly_chart(bar_chart, width='stretch')

# ---- Simple guide to the rest of the app ----
st.subheader("Explore the App")
st.markdown(
    """
    Use the sidebar on the left to navigate:

    - **📊 Facility Data** — browse and filter the full dataset
    - **📈 Trends & Insights** — see how risk changes over time
    - **🤖 Risk Predictor** — enter your own values and get a live risk prediction
    """
)

show_footer()

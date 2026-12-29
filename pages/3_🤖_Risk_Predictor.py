# pages/3_🤖_Risk_Predictor.py
# -----------------------------------------------------------------
# This is the most interactive page in the app.
# The user moves sliders to describe a hypothetical facility,
# and a trained Machine Learning model predicts its risk category
# LIVE, right on the page.
#
# The model itself was trained ahead of time by train_model.py
# and simply loaded here (fast, and nothing can go wrong live).
# -----------------------------------------------------------------

import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
from sklearn.ensemble import RandomForestClassifier

from style import set_page_config, apply_custom_style, show_footer, RISK_COLORS
from data_generator import generate_facility_dataset

set_page_config("Risk Predictor")
apply_custom_style()


@st.cache_resource
def load_model():
    # Try to load the saved model first (fast).
    try:
        return joblib.load("models/risk_model.pkl")
    except Exception:
        # If the file is missing or made with a different scikit-learn
        # version, quickly train a fresh model instead (takes ~1 second).
        data = generate_facility_dataset()
        feature_columns = ["temperature_c", "humidity_pct", "rainfall_mm",
                           "air_quality_index", "downtime_hours"]
        fresh_model = RandomForestClassifier(n_estimators=100, random_state=42)
        fresh_model.fit(data[feature_columns], data["risk_category"])
        return fresh_model


model = load_model()

st.title("🤖 Live Risk Predictor")
st.write(
    "Move the sliders below to describe a facility's conditions. "
    "The trained model will predict its climate risk category instantly."
)

st.subheader("Enter Facility Conditions")

col1, col2 = st.columns(2)

with col1:
    temperature = st.slider("Temperature (°C)", min_value=15.0, max_value=45.0, value=28.0, step=0.5)
    humidity = st.slider("Humidity (%)", min_value=10.0, max_value=100.0, value=55.0, step=1.0)
    rainfall = st.slider("Rainfall (mm)", min_value=0.0, max_value=200.0, value=80.0, step=5.0)

with col2:
    air_quality_index = st.slider("Air Quality Index", min_value=20.0, max_value=200.0, value=70.0, step=1.0)
    downtime_hours = st.slider("Downtime (hours/month)", min_value=0.0, max_value=30.0, value=5.0, step=0.5)

# ---- Put the slider values into a table, in the same column order the model was trained on ----
input_data = pd.DataFrame([{
    "temperature_c": temperature,
    "humidity_pct": humidity,
    "rainfall_mm": rainfall,
    "air_quality_index": air_quality_index,
    "downtime_hours": downtime_hours,
}])

# ---- Run the prediction ----
predicted_category = model.predict(input_data)[0]
predicted_probabilities = model.predict_proba(input_data)[0]

st.subheader("Prediction Result")

# Show a color-coded result box depending on the predicted category
if predicted_category == "High":
    st.error(f"⚠️ Predicted Risk Category: **{predicted_category}**")
elif predicted_category == "Medium":
    st.warning(f"🟡 Predicted Risk Category: **{predicted_category}**")
else:
    st.success(f"✅ Predicted Risk Category: **{predicted_category}**")

# ---- Show the model's confidence for each category ----
st.write("Model confidence for each risk category:")

probability_table = pd.DataFrame({
    "Risk Category": model.classes_,
    "Confidence": predicted_probabilities,
})

confidence_chart = px.bar(
    probability_table,
    x="Risk Category",
    y="Confidence",
    color="Risk Category",
    color_discrete_map=RISK_COLORS,
    range_y=[0, 1],
)
st.plotly_chart(confidence_chart, width='stretch')

st.info(
    "ℹ️ This model is a Random Forest Classifier trained on the simulated "
    "facility dataset. It predicts Low, Medium, or High risk."
)

st.caption(
    "💡 Tip: for the most realistic predictions, keep the sliders in "
    "combinations that make physical sense together — for example, "
    "high temperature usually comes with higher downtime, not very low "
    "downtime. Unusual combinations the model never saw during training "
    "can produce less reliable predictions, which is expected ML behavior."
)

show_footer()

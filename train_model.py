# train_model.py
# -----------------------------------------------------------------
# This script trains a simple machine learning model and saves it
# to a file. It is meant to be run ONCE, not every time the app opens.
# This keeps the live app fast and avoids ever re-training the model
# while someone is actively using it.
#
# Run it from a terminal with:   python train_model.py
# -----------------------------------------------------------------

import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

from data_generator import generate_facility_dataset

print("Step 1: Generating training data...")
dataframe = generate_facility_dataset()

# These are the columns the model will learn from
FEATURE_COLUMNS = [
    "temperature_c",
    "humidity_pct",
    "rainfall_mm",
    "air_quality_index",
    "downtime_hours",
]

X = dataframe[FEATURE_COLUMNS]
y = dataframe["risk_category"]

print("Step 2: Splitting into training and test sets...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("Step 3: Training the Random Forest model...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Check accuracy on data the model has NOT seen before
accuracy = model.score(X_test, y_test)
print(f"Step 4: Done training. Test accuracy: {accuracy:.2%}")

print("Step 5: Saving the model to models/risk_model.pkl ...")
joblib.dump(model, "models/risk_model.pkl")

print("All done! The model is ready for the app to use.")

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load Dataset
df = pd.read_csv("dataset/Sleep_health_and_lifestyle_dataset.csv")

# Remove Person ID
df.drop("Person ID", axis=1, inplace=True)

# Fill Missing Values
df["Sleep Disorder"] = df["Sleep Disorder"].fillna("None")

# Store Label Encoders
encoders = {}

# Columns to Encode
categorical_columns = [
    "Gender",
    "Occupation",
    "BMI Category",
    "Blood Pressure",
    "Sleep Disorder"
]

# Encode each column and save encoder
for col in categorical_columns:
    encoder = LabelEncoder()
    df[col] = encoder.fit_transform(df[col])
    encoders[col] = encoder

# Features and Target
X = df.drop("Quality of Sleep", axis=1)
y = df["Quality of Sleep"]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train Model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)

# Save Model
joblib.dump(model, "model/sleep_model.pkl")

# Save Encoders
joblib.dump(encoders, "model/encoders.pkl")

print("Model Saved Successfully!")
print("Encoders Saved Successfully!")
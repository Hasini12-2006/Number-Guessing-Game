import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.preprocessing import LabelEncoder

# --- Sample dataset (replace with your real soil dataset) ---
data = {
    'pH':[6.5, 7.0, 5.8, 6.2, 7.5],
    'N':[50, 40, 60, 55, 30],
    'P':[30, 25, 35, 28, 20],
    'K':[40, 45, 50, 42, 35],
    'OrganicCarbon':[1.2, 1.0, 1.5, 1.3, 0.8],
    'Moisture':[20, 25, 18, 22, 30],
    'Texture':['Loamy','Clay','Sandy','Loamy','Clay'],
    'Crop':['Wheat','Rice','Maize','Wheat','Barley']
}
df = pd.DataFrame(data)

# --- Preprocessing ---
X = df.drop('Crop', axis=1)
y = df['Crop']
X['Texture'] = LabelEncoder().fit_transform(X['Texture'])
y_encoder = LabelEncoder()
y_encoded = y_encoder.fit_transform(y)

# Train models
rf_model = RandomForestClassifier(n_estimators=100, random_state=42).fit(X, y_encoded)
xgb_model = XGBClassifier(use_label_encoder=False, eval_metric='mlogloss').fit(X, y_encoded)

# --- Streamlit UI ---
st.title("🌱 AI-Powered Crop Recommendation")

pH = st.number_input("Soil pH", 0.0, 14.0, 6.5)
N = st.number_input("Nitrogen (N)", 0, 200, 50)
P = st.number_input("Phosphorus (P)", 0, 200, 30)
K = st.number_input("Potassium (K)", 0, 200, 40)
OrganicCarbon = st.number_input("Organic Carbon (%)", 0.0, 5.0, 1.2)
Moisture = st.number_input("Moisture (%)", 0, 100, 20)
Texture = st.selectbox("Soil Texture", ["Loamy", "Clay", "Sandy"])

if st.button("Recommend Crops"):
    texture_map = {'Loamy':0, 'Clay':1, 'Sandy':2}
    soil_input = pd.DataFrame([{
        'pH':pH, 'N':N, 'P':P, 'K':K,
        'OrganicCarbon':OrganicCarbon,
        'Moisture':Moisture,
        'Texture':texture_map[Texture]
    }])
    
    rf_probs = rf_model.predict_proba(soil_input)
    xgb_probs = xgb_model.predict_proba(soil_input)
    avg_probs = (rf_probs + xgb_probs) / 2
    
    crop_labels = y_encoder.classes_
    top3_idx = np.argsort(avg_probs[0])[::-1][:3]
    st.subheader("Top 3 Recommended Crops")
    for i in top3_idx:
        st.write(f"{crop_labels[i]} (Suitability Score: {avg_probs[0][i]:.2f})")

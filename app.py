import os
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Mobile Price Prediction", page_icon="📱", layout="centered")

MODEL_PATH = "mobile_price_model.pkl"

st.title("📱 Mobile Price Prediction")
st.write("Enter smartphone specifications to estimate the price.")

if not os.path.exists(MODEL_PATH):
    st.error(f"Model file not found: {MODEL_PATH}")
    st.stop()

try:
    model = joblib.load(MODEL_PATH)
except Exception as e:
    st.error("Model could not be loaded.")
    st.code(str(e))
    st.info("Re-save the model from your notebook using joblib and upload the new .pkl file.")
    st.stop()

brand = st.selectbox("Brand", ["Samsung", "Apple", "Xiaomi", "Realme", "OnePlus", "Oppo", "Vivo"])
screen = st.number_input("Screen Size (inches)", min_value=4.0, max_value=7.5, value=6.5, step=0.1)
front = st.number_input("Front Camera (MP)", min_value=2, max_value=64, value=16)
back = st.number_input("Back Camera (MP)", min_value=8, max_value=200, value=64)
battery = st.number_input("Battery (mAh)", min_value=2000, max_value=7000, value=5000, step=100)
ram = st.selectbox("RAM (GB)", [2, 4, 6, 8, 12, 16])
rom = st.selectbox("ROM (GB)", [32, 64, 128, 256, 512])
clock = st.number_input("Processor Speed (GHz)", min_value=1.0, max_value=4.0, value=2.5, step=0.1)

if st.button("Predict Price"):
    input_data = pd.DataFrame([{
        "Brand": brand,
        "Screen_Size_in": screen,
        "Front_Camera_MP": front,
        "Back_Camera_MP": back,
        "Battery_mAh": battery,
        "RAM_GB": ram,
        "ROM_GB": rom,
        "Clock_Speed_Ghz": clock
    }])

    try:
        prediction = model.predict(input_data)[0]
        st.success(f"Estimated Price: ₹{int(prediction):,}")
    except Exception as e:
        st.error("Prediction failed.")
        st.code(str(e))
        st.warning("Your model may expect different column names, preprocessing, or encoded inputs.")
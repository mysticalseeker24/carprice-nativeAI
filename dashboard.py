import streamlit as st
import requests
from openai import OpenAI
import os

# --- SETUP ---
st.set_page_config(page_title="Car Price Pro", layout="wide", page_icon="🚗")
API_URL = "http://127.0.0.1:8001/predict"
# Hardcoded Key as requested
OPENROUTER_KEY = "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"

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_KEY
)

# --- HELPERS ---
def get_ai_response(prompt, model="google/gemini-3-flash-preview"):
    try:
        res = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            extra_headers={"HTTP-Referer": "http://localhost:8501", "X-Title": "CarWorkshop"}
        )
        return res.choices[0].message.content
    except Exception as e:
        return f"Error: {e}"

# --- UI ---
st.title("🚗 Intelligent Car Consultant")

if "prediction" not in st.session_state:
    st.session_state.prediction = None

# Tabs for better UI
tab1, tab2, tab3 = st.tabs(["💰 Price Predictor", "🚀 Upgrade Planner", "🤖 AI Chatbot"])

# TAB 1: PREDICTOR
with tab1:
    st.header("Get Market Value")
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Car Model", "swift")
        year = st.slider("Mfg Year", 2000, 2025, 2015)
        kms = st.number_input("Odometer (Kms)", 20000)
        price = st.number_input("Showroom Price (Lakhs)", 5.0)
    with col2:
        fuel = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG"])
        seller = st.selectbox("Seller", ["Dealer", "Individual"])
        trans = st.selectbox("Transmission", ["Manual", "Automatic"])
        owner = st.selectbox("Previous Owners", [0, 1, 3])

    if st.button("Predict Valuation", type="primary"):
        payload = {
            "Car_Name": name, "Year": year, "Present_Price": price, "Kms_Driven": kms,
            "Fuel_Type": fuel, "Seller_Type": seller, "Transmission": trans, "Owner": owner
        }
        try:
            res = requests.post(API_URL, json=payload)
            if res.status_code == 200:
                pred = res.json()["predicted_price"]
                st.session_state.prediction = pred
                st.session_state.car_details = f"{year} {name} ({fuel})"
                st.success(f"### Estimated Value: ₹{pred:.2f} Lakhs")
            else:
                st.error("Backend Error")
        except:
            st.error("Is the backend running? (uvicorn main_api:app)")

# TAB 2: UPGRADE PLANNER
with tab2:
    st.header("Plan Your Next Car")
    if st.session_state.prediction:
        st.info(f"Current Asset: **{st.session_state.car_details}** worth **₹{st.session_state.prediction:.2f} Lakhs**")
        
        extra = st.number_input("Add Extra Budget (Lakhs)", 5.0)
        if st.button("Recommend Upgrade Path"):
            total = st.session_state.prediction + extra
            prompt = f"""
            I have a car worth {st.session_state.prediction} Lakhs. I can add {extra} Lakhs.
            Total Budget: {total} Lakhs.
            Suggest 3 best used car upgrades in India for {total} Lakhs.
            Explain why they are better than my {st.session_state.car_details}.
            """
            with st.spinner("AI analyzing market..."):
                st.markdown(get_ai_response(prompt))
    else:
        st.warning("Please predict a car price in Tab 1 first.")

# TAB 3: GENERAL CHATBOT
with tab3:
    st.header("Ask the Auto Expert")
    
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("Ask about cars, maintenance, or reviews..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                # Construct chat history for context (simplified)
                full_prompt = "You are a helpful car expert.\n" + "\n".join([f"{m['role']}: {m['content']}" for m in st.session_state.messages])
                response = get_ai_response(full_prompt)
                st.markdown(response)
        
        st.session_state.messages.append({"role": "assistant", "content": response})

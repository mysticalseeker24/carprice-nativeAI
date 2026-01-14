import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel
from sklearn.ensemble import RandomForestRegressor
import uvicorn
import os

# --- CONFIG ---
DATA_PATH = "cardekho_data.csv"
PORT = 8001

app = FastAPI(title="Car Price API Pro")

# --- DATA SCHEMA ---
class CarInput(BaseModel):
    Car_Name: str
    Year: int
    Present_Price: float
    Kms_Driven: int
    Fuel_Type: str
    Seller_Type: str
    Transmission: str
    Owner: int

# --- MODEL STATE ---
model = None
model_columns = None

def train_model():
    global model, model_columns
    if not os.path.exists(DATA_PATH):
        print(f"❌ Data file not found: {DATA_PATH}")
        return

    print("🔄 Training Model...")
    df = pd.read_csv(DATA_PATH)
    X = df.drop("Selling_Price", axis=1)
    y = df["Selling_Price"]
    
    # Encode
    categorical_cols = ["Fuel_Type", "Seller_Type", "Transmission", "Owner", "Car_Name"]
    X_encoded = pd.get_dummies(X, columns=categorical_cols, drop_first=True)
    model_columns = list(X_encoded.columns)
    
    # Fit
    reg = RandomForestRegressor(n_estimators=100, random_state=42)
    reg.fit(X_encoded, y)
    model = reg
    print("✅ Model Trained!")

@app.on_event("startup")
def startup_event():
    train_model()

# --- ENDPOINTS ---
@app.get("/")
def root():
    return {"status": "online", "model_loaded": model is not None}

@app.post("/predict")
def predict_price(data: CarInput):
    if not model:
        return {"error": "Model not loaded"}
    
    # Preprocess
    input_df = pd.DataFrame([data.dict()])
    categorical_cols = ["Fuel_Type", "Seller_Type", "Transmission", "Owner", "Car_Name"]
    input_encoded = pd.get_dummies(input_df, columns=categorical_cols, drop_first=True)
    
    # Align columns
    for col in model_columns:
        if col not in input_encoded.columns:
            input_encoded[col] = 0
    
    input_encoded = input_encoded[model_columns]
    
    # Predict
    pred = model.predict(input_encoded)[0]
    return {"predicted_price": float(pred)}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=PORT)

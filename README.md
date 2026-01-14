# 🚗 Intelligent Car Consultant (Car Price Pro)

A powerful AI-integrated Full Stack application to predict used car prices and provide intelligent upgrade recommendations.

## 🌟 About the Project
This project combines **Machine Learning (Random Forest)** with **Generative AI (Gemini Flash)** to create a smart car consultant.

**Key Features:**
1.  **💰 Price Predictor**: Accurately estimates market value based on Year, Mileage, Fuel, etc. using a trained ML model.
2.  **🚀 AI Upgrade Planner**: Uses an LLM to suggest the best "next car" for you based on your current car's value + extra budget.
3.  **🤖 Auto-Expert Chatbot**: A built-in AI assistant to answer any maintenance or automotive queries.
4.  **⚡ Fast & Modular**: Built with **FastAPI** (Backend) and **Streamlit** (Frontend) for high performance.

---

## 🛠️ Setup & Installation

### Option 1: Virtual Environment (Recommended)
```bash
# 1. Create Environment
python -m venv venv

# 2. Activate
# Windows:
.\venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 3. Install Dependencies
pip install -r requirements.txt
```

### Option 2: Conda Environment
```bash
# 1. Create & Activate
conda create -n car-workshop python=3.10 -y
conda activate car-workshop

# 2. Install Dependencies
pip install -r requirements.txt
```

---

## 🚀 How to Run

**Step 1: Start the Backend (API)**
This runs the ML training and starts the server.
```bash
uvicorn main_api:app --reload --port 8001
```

**Step 2: Start the Dashboard (Frontend)**
Open a new terminal and run:
```bash
streamlit run dashboard.py
```

---

## 📂 Project Structure
*   `main_api.py`: Backend brain (Models + API).
*   `dashboard.py`: Frontend UI (Streamlit + AI).
*   `cardekho_data.csv`: Used car dataset.
*   `requirements.txt`: List of dependencies.

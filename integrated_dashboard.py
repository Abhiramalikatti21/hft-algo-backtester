# integrated_dashboard.py
import streamlit as st
import os
import pandas as pd
import joblib

# --- DIRECT IMPORTS (No API Calls) ---
# We import the logic directly so we don't need a backend server
from engine.backtester import Backtester
try:
    from engine.ml_strategy import MLStrategy
except ImportError:
    MLStrategy = None

# --- SETUP PATHS ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

# --- PAGE CONFIG ---
st.set_page_config(page_title="HFT Backtester", layout="wide")
st.title("⚡ HFT Algo Dashboard (Integrated)")

# --- SIDEBAR ---
st.sidebar.header("Configuration")
start_balance = st.sidebar.number_input("Starting Capital ($)", value=10000.0)

# --- HELPER: SIMPLE STRATEGY ---
class SimpleStrategy:
    def on_tick(self, row):
        # Buy if price drops, Sell if price rises (Mean Reversion)
        if row['price'] < row['mid_price']:
            return "BUY"
        elif row['price'] > row['mid_price']:
            return "SELL"
        return None

# --- MAIN LOGIC ---
if st.sidebar.button("Run Simulation"):
    with st.spinner("Processing Tick Data..."):
        try:
            # 1. Setup Files
            data_file = os.path.join(DATA_DIR, "tick_data.csv")
            model_file = os.path.join(DATA_DIR, "rf_model.pkl")
            
            if not os.path.exists(data_file):
                st.error(f"❌ Critical Error: Could not find data file at {data_file}")
                st.stop()

            # 2. Select Strategy
            strategy = None
            if os.path.exists(model_file) and MLStrategy:
                try:
                    strategy = MLStrategy(model_path=model_file)
                    st.success("✅ ML Model Loaded Successfully")
                except Exception:
                    st.warning("⚠️ ML Model failed. Using Simple Strategy.")
                    strategy = SimpleStrategy()
            else:
                st.warning("⚠️ ML Model not found. Using Simple Strategy.")
                strategy = SimpleStrategy()

            # 3. Run Engine DIRECTLY (No Requests/API)
            engine = Backtester(strategy=strategy, start_cash=start_balance)
            results = engine.run(data_file)
            
            # 4. Display Results
            col1, col2, col3 = st.columns(3)
            col1.metric("Final Balance", f"${results['final_value']}")
            col2.metric("Total Trades", results['total_trades'])
            col3.metric("Return", f"{results['return_pct']}%")
            
            st.subheader("Equity Curve")
            chart_data = pd.DataFrame(results['pnl_data'], columns=["Portfolio Value"])
            st.line_chart(chart_data)

        except Exception as e:
            st.error(f"An error occurred: {e}")
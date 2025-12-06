# dashboard.py
import streamlit as st
import requests
import pandas as pd

# 1. Setup Page
st.set_page_config(page_title="HFT Backtester", layout="wide")
st.title("⚡ HFT Algo Dashboard")

# 2. Sidebar Controls
st.sidebar.header("Configuration")
start_balance = st.sidebar.number_input("Starting Capital ($)", value=10000.0)

if st.sidebar.button("Run Simulation"):
    with st.spinner("Running ML Backtest..."):
        try:
            # 3. Call the FastAPI Backend
            response = requests.post(
                "http://127.0.0.1:8000/run_simulation",
                json={"start_balance": start_balance}
            )
            
            if response.status_code == 200:
                data = response.json()
                
                # 4. Display Metrics
                col1, col2, col3 = st.columns(3)
                col1.metric("Final Balance", f"${data['final_balance']}")
                col2.metric("Total Trades", data['total_trades'])
                col3.metric("Return", f"{data['return_pct']}%")
                
                # 5. Plot the Equity Curve
                st.subheader("Equity Curve (PnL)")
                chart_data = pd.DataFrame(data['equity_curve'], columns=["Portfolio Value"])
                st.line_chart(chart_data)
                
            else:
                st.error("Error connecting to backend.")
                
        except Exception as e:
            st.error(f"Connection failed: {e}")
            st.info("Make sure 'app.py' is running in another terminal!")
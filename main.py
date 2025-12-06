# main.py
from engine.ml_strategy import MLStrategy  # <--- CHANGED
from engine.backtester import Backtester

def main():
    print("Initializing ML Strategy...")
    # 1. Load the Machine Learning Strategy
    strat = MLStrategy(model_path="data/rf_model.pkl")
    
    # 2. Initialize Engine
    engine = Backtester(strategy=strat)
    
    # 3. Run Simulation
    results = engine.run("data/tick_data.csv")
    
    # 4. Print Results
    print("\n--- ML Backtest Complete ---")
    print(f"Total Trades: {results['total_trades']}")
    print(f"Final Portfolio Value: ${results['final_value']}")
    print(f"Return: {results['return_pct']}%")

if __name__ == "__main__":
    main()
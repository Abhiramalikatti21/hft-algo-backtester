# generate_data.py
import pandas as pd
import numpy as np
import random

def generate_tick_data(rows=10000):
    print("Generating Synthetic HFT Data...")
    
    # Initial Price
    price = 100.00
    data = []
    
    for i in range(rows):
        # 1. Random Walk Price Movement
        shock = np.random.normal(0, 0.02)
        price += shock
        
        # 2. Spread Simulation (Difference between Bid and Ask)
        spread = random.uniform(0.01, 0.03)
        mid_price = price
        best_bid = round(mid_price - (spread/2), 2)
        best_ask = round(mid_price + (spread/2), 2)
        
        # 3. Volume/Liquidity Simulation
        bid_qty = random.randint(100, 5000)
        ask_qty = random.randint(100, 5000)
        
        data.append([i, best_bid, best_ask, bid_qty, ask_qty, mid_price])
        
    df = pd.DataFrame(data, columns=["timestamp", "bid", "ask", "bid_qty", "ask_qty", "price"])
    df.to_csv("data/tick_data.csv", index=False)
    print("Data saved to data/tick_data.csv")

if __name__ == "__main__":
    generate_tick_data()
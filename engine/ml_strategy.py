# engine/ml_strategy.py
import joblib
import pandas as pd
import numpy as np
from .strategy import Strategy

class MLStrategy(Strategy):
    def __init__(self, model_path="data/rf_model.pkl"):
        # Load the trained brain
        self.model = joblib.load(model_path)
        
    def on_tick(self, row):
        # 1. Recreate the EXACT features we trained on
        # Row comes in as a Pandas Series, so we can access directly
        obi = (row['bid_qty'] - row['ask_qty']) / (row['bid_qty'] + row['ask_qty'])
        spread = row['ask'] - row['bid']
        
        # Prepare single row for prediction
        # Order must match training: ['obi', 'spread', 'bid_qty', 'ask_qty']
        features = pd.DataFrame([{
            'obi': obi, 
            'spread': spread, 
            'bid_qty': row['bid_qty'], 
            'ask_qty': row['ask_qty']
        }])
        
        # 2. Ask the Brain: "Will price go UP?"
        prediction = self.model.predict(features)[0]
        
        # 3. Decision Logic
        # If Model says UP (1) -> BUY
        # If Model says DOWN (0) -> SELL (Simple logic for now)
        
        if prediction == 1:
            return "BUY"
        else:
            return "SELL"
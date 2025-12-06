# engine/backtester.py
import pandas as pd

class Backtester:
    def __init__(self, strategy, start_cash=10000):
        self.strategy = strategy
        self.cash = start_cash
        self.inventory = 0
        self.history = [] # To store trade logs
        self.pnl_history = [] # To store equity curve

    def run(self, data_path):
        df = pd.read_csv(data_path)
        print(f"Running backtest on {len(df)} ticks...")

        for index, row in df.iterrows():
            # 1. Get Signal from Strategy
            signal = self.strategy.on_tick(row)
            
            # 2. Execution Logic (Simulation)
            current_mid_price = row['price']
            
            if signal == "BUY":
                # Assume we buy 1 share at the ASK price (Crossing the spread)
                execution_price = row['ask'] 
                if self.cash >= execution_price:
                    self.cash -= execution_price
                    self.inventory += 1
                    self.log_trade("BUY", execution_price, row['timestamp'])
            
            elif signal == "SELL":
                # Assume we sell 1 share at the BID price
                execution_price = row['bid']
                if self.inventory > 0:
                    self.cash += execution_price
                    self.inventory -= 1
                    self.log_trade("SELL", execution_price, row['timestamp'])
            
            # 3. Mark to Market (Calculate Portfolio Value)
            total_value = self.cash + (self.inventory * current_mid_price)
            self.pnl_history.append(total_value)

        return self.get_summary()

    def log_trade(self, side, price, time):
        self.history.append({
            "time": time,
            "side": side,
            "price": price
        })

    def get_summary(self):
        # Calculate total return
        start_val = self.pnl_history[0] if self.pnl_history else 10000
        end_val = self.pnl_history[-1] if self.pnl_history else 10000
        return {
            "total_trades": len(self.history),
            "final_value": round(end_val, 2),
            "return_pct": round(((end_val - start_val) / start_val) * 100, 2),
            "pnl_data": self.pnl_history
        }
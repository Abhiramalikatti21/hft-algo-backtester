# engine/strategy.py
class Strategy:
    def on_tick(self, tick_data):
        """
        Input: A dictionary/row of tick data (bid, ask, sizes)
        Output: "BUY", "SELL", or None
        """
        raise NotImplementedError("Strategy must implement on_tick method")

class ObImbalanceStrategy(Strategy):
    """
    A simple HFT strategy based on Order Book Imbalance (OBI).
    Formula: (BidQty - AskQty) / (BidQty + AskQty)
    """
    def __init__(self, threshold=0.5):
        self.threshold = threshold

    def on_tick(self, row):
        # Calculate Imbalance
        bid_vol = row['bid_qty']
        ask_vol = row['ask_qty']
        imbalance = (bid_vol - ask_vol) / (bid_vol + ask_vol)
        
        # Signal Generation
        if imbalance > self.threshold:
            return "BUY" # Buying pressure is high
        elif imbalance < -self.threshold:
            return "SELL" # Selling pressure is high
        return None
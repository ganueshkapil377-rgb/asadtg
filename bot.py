import ccxt
import time

# --- AUTO CONFIGURATION ---
API_KEY = 'vpLXWjhsqNWMnAvWKmOqokZ1X7urbdHGztJkrHVLcZb7MsG66DFXuZBg86gwzLp1'
SECRET_KEY = 'Y9K7iZnCugIiEbooOKt2BTCV12W9UPHjM6ivg9czChnmhBBRcRcWqShicYKcrcum'

# Exchange Setup
exchange = ccxt.binance({
    'apiKey': API_KEY,
    'secret': SECRET_KEY,
    'enableRateLimit': True,
})
exchange.set_sandbox_mode(True) # Demo Account Active

def trade_logic():
    print("🤖 Bot Active: Scanning for Triple Loop Profit...")
    while True:
        try:
            # Step 1: Market Rates Check
            tickers = exchange.fetch_tickers(['BTC/USDT', 'ETH/BTC', 'ETH/USDT'])
            
            p1 = tickers['BTC/USDT']['ask'] # Buy BTC
            p2 = tickers['ETH/BTC']['ask']  # Buy ETH
            p3 = tickers['ETH/USDT']['bid'] # Sell ETH
            
            # Profit Calculation ($100 Investment)
            final_amt = (100 / p1 / p2) * p3
            profit = final_amt - 100

            if profit > 0.03: # Agar ₹2-3 ka bhi profit dikhe
                print(f"💰 PROFIT DETECTED: ${profit:.4f} | Executing Trade...")
                # Automatic Demo Order
                exchange.create_market_buy_order('BTC/USDT', 0.001)
                print("✅ Trade Placed in Demo Account!")
            else:
                print(f"Scanning... Net: {profit:.4f}", end='\r')

            time.sleep(1) # Har second check karega

        except Exception as e:
            print(f"\nConnection Error: {e}")
            time.sleep(10)

if __name__ == "__main__":
    trade_logic()

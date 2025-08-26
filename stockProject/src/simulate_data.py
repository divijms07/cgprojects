import pandas as pd
import random
from datetime import datetime, timedelta

# Simulate 100 trades for a stock
def generate_stock_data():
    data = []
    base_time = datetime.now()
    for i in range(100):
        trade_time = base_time + timedelta(seconds=i * 10)
        price = round(random.uniform(100, 150), 2)
        volume = random.randint(10, 1000)
        data.append((trade_time, 'AAPL', price, volume))
    return pd.DataFrame(data, columns=['trade_time', 'ticker', 'price', 'volume'])

df = generate_stock_data()
df.to_csv("stock_trades.csv", index=False)

import pandas as pd
import matplotlib.pyplot as plt
import os

# Ensure the visualizations directory exists
os.makedirs('../visualizations', exist_ok=True)

# Load the CSV file
df = pd.read_csv('./stock_trades.csv', parse_dates=['trade_time'])

# Resample to 5-minute intervals for simplicity
df.set_index('trade_time', inplace=True)
df_resampled = df.resample('5T').agg({'price': 'mean', 'volume': 'sum'}).dropna()

# Plot stock price trend
plt.figure(figsize=(10, 5))
plt.plot(df_resampled.index, df_resampled['price'], marker='o', linestyle='-', color='blue')
plt.title('AAPL Stock Price Trend (5-min intervals)')
plt.xlabel('Time')
plt.ylabel('Average Price')
plt.grid(True)
plt.tight_layout()
plt.savefig('../visualizations/simplified_price_trend.png')

# Plot trade volume trend
plt.figure(figsize=(10, 5))
plt.plot(df_resampled.index, df_resampled['volume'], marker='o', linestyle='-', color='green')
plt.title('AAPL Trade Volume Trend (5-min intervals)')
plt.xlabel('Time')
plt.ylabel('Total Volume')
plt.grid(True)
plt.tight_layout()
plt.savefig('../visualizations/simplified_volume_trend.png')

print("✅ Visualizations saved in the 'visualizations/' folder.")

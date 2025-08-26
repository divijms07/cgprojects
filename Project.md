
# 📊 Financial Market Data Warehouse (Stock-Only Version)

## 🧠 Project Overview
This project builds a simplified Financial Market Data Warehouse focused on stock data (e.g., AAPL). It simulates trade data, performs intraday aggregation using PySpark, and visualizes trends using Python.

---

## 🗂️ Folder Structure
```
financial_dwh_stock/
├── scripts/
│   ├── simulate_data.py         # (Optional) Script to generate stock data
│   ├── spark_aggregation.py     # PySpark job for intraday aggregation
│   └── visualize_trades.py      # Python script for simplified visualization
│   └── stock_trades.csv
├── visualizations/
│   ├── simplified_price_trend.png
│   └── simplified_volume_trend.png
├── Project.md                    # Project overview
```

---

## ⚙️ Setup Instructions

### 1. Create Virtual Environment
In PyCharm:
- Create a new project
- Enable "New environment using Virtualenv"
- Choose Python 3.10 or later

### 2. Install Dependencies
```bash
pip install pandas matplotlib pyspark
```

### 3. Prepare Data
Place your `stock_trades.csv` file in the `data/` folder. It should contain columns:
- `trade_time` (timestamp)
- `ticker` (e.g., AAPL)
- `price` (float)
- `volume` (int)

---

## 🔁 Intraday Aggregation with PySpark
Use `spark_aggregation.py` to group trades into 15-minute intervals and compute average price and volume.

---

## 📊 Visualization
Run `visualize_trades.py` to generate simplified line plots:
- `simplified_price_trend.png`
- `simplified_volume_trend.png`

These are saved in the `visualizations/` folder.

---

## ✅ Example Output
- AAPL price trend over time
- AAPL trade volume trend over time

---

## 📌 Notes
- You can extend this project to include forex and commodities.
- Consider using Streamlit or Plotly Dash for interactive dashboards.


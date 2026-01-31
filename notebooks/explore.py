"""
Interactive exploration script
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.data_fetcher import StockDataFetcher
from src.data_analyzer import StockAnalyzer
import pandas as pd
import matplotlib.pyplot as plt

print("🔍 Interactive Stock Analysis")
print("="*50)

# User input
ticker = input("Enter stock ticker (e.g., BBCA.JK): ").strip().upper()
if not ticker:
    ticker = "BBCA.JK"

days = input("Days to analyze (default 365): ").strip()
if not days:
    days = 365
else:
    days = int(days)

# Fetch data
print(f"\n📥 Fetching data for {ticker}...")
fetcher = StockDataFetcher()

from datetime import datetime, timedelta
end_date = datetime.now().strftime("%Y-%m-%d")
start_date = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")

data = fetcher.fetch_stock_data(ticker, start_date, end_date)

if data is not None:
    # Analyze
    analyzer = StockAnalyzer()
    analyzed = analyzer.analyze_stock(data, ticker)
    
    # Display metrics
    metrics = analyzed.attrs.get('metrics', {})
    
    print(f"\n📊 ANALYSIS RESULTS for {ticker}:")
    print("-" * 40)
    for key, value in metrics.items():
        print(f"{key.replace('_', ' ').title()}: {value}")
    
    # Simple plot
    plt.figure(figsize=(12, 6))
    plt.plot(analyzed.index, analyzed['Close'], label='Close Price', linewidth=2)
    
    if 'SMA_20' in analyzed.columns:
        plt.plot(analyzed.index, analyzed['SMA_20'], label='SMA 20', alpha=0.7)
    
    plt.title(f'{ticker} Stock Price', fontsize=14, fontweight='bold')
    plt.xlabel('Date')
    plt.ylabel('Price (IDR)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
    
    print(f"\n✅ Analysis complete for {ticker}")
    print(f"📅 Period: {start_date} to {end_date}")
    print(f"📈 Data points: {len(analyzed)}")
    
else:
    print(f"❌ Could not fetch data for {ticker}")
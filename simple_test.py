#!/usr/bin/env python3
"""
Simple test untuk yfinance
"""
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

print("🧪 Testing Yahoo Finance API")
print("="*50)

# Gunakan tanggal yang valid
end_date = datetime.now().strftime("%Y-%m-%d")
start_date = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")

print(f"📅 Periode: {start_date} hingga {end_date}")

# Test dengan beberapa ticker
test_tickers = ["BBCA.JK", "AAPL", "TLKM.JK", "GOOGL"]

for ticker in test_tickers:
    try:
        print(f"\n📥 Testing {ticker}...")
        
        # Download dengan periode lebih pendek untuk testing
        data = yf.download(
            ticker,
            start=start_date,
            end=end_date,
            progress=False,
            auto_adjust=True
        )
        
        if not data.empty:
            print(f"✅ Success! {len(data)} rows")
            print(f"   Columns: {list(data.columns)}")
            print(f"   Date range: {data.index[0].date()} to {data.index[-1].date()}")
            print(f"   Close price range: {data['Close'].min():.0f} - {data['Close'].max():.0f}")
            
            # Save sample
            data.to_csv(f"test_{ticker.replace('.', '_')}.csv")
            print(f"   💾 Saved: test_{ticker.replace('.', '_')}.csv")
        else:
            print(f"❌ No data for {ticker}")
            
    except Exception as e:
        print(f"❌ Error for {ticker}: {str(e)[:100]}")

print("\n" + "="*50)
print("✅ Test complete!")
print("\n📋 Files created:")
import os
for file in os.listdir('.'):
    if file.startswith('test_') and file.endswith('.csv'):
        print(f"  • {file}")
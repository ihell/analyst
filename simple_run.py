#!/usr/bin/env python3
"""
Test script minimal
"""
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

print("🧪 Simple Test Script")
print("="*50)

# Test 1: Import libraries
print("\n1. Testing imports...")
try:
    import numpy as np
    import matplotlib.pyplot as plt
    print("✅ All imports successful")
except ImportError as e:
    print(f"❌ Import error: {e}")

# Test 2: Download data
print("\n2. Testing data download...")
try:
    data = yf.download("BBCA.JK", period="1mo", progress=False)
    if not data.empty:
        print(f"✅ Downloaded {len(data)} rows")
        print(f"   Columns: {list(data.columns)}")
        print(f"   Date range: {data.index[0].date()} to {data.index[-1].date()}")
    else:
        print("❌ No data returned")
except Exception as e:
    print(f"❌ Download error: {e}")

# Test 3: Basic analysis
print("\n3. Testing basic analysis...")
try:
    if 'data' in locals() and not data.empty:
        # Calculate returns
        data['Returns'] = data['Close'].pct_change() * 100
        total_return = ((data['Close'].iloc[-1] - data['Close'].iloc[0]) / data['Close'].iloc[0]) * 100
        
        print(f"✅ Analysis successful")
        print(f"   Start price: Rp {data['Close'].iloc[0]:,.0f}")
        print(f"   End price: Rp {data['Close'].iloc[-1]:,.0f}")
        print(f"   Total return: {total_return:.2f}%")
        print(f"   Avg daily return: {data['Returns'].mean():.2f}%")
        print(f"   Volatility: {data['Returns'].std():.2f}%")
        
        # Save test data
        data.to_csv('test_output.csv')
        print(f"   💾 Saved test data to test_output.csv")
        
except Exception as e:
    print(f"❌ Analysis error: {e}")

print("\n" + "="*50)
print("✅ Test complete!")
print("="*50)
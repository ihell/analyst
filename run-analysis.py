#!/usr/bin/env python3
"""
Stock Analysis - Fixed Version
"""
import sys
import os
from datetime import datetime, timedelta

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

print("="*60)
print("📊 STOCK ANALYSIS - FIXED VERSION")
print("="*60)

try:
    import yfinance as yf
    import pandas as pd
    import matplotlib.pyplot as plt
    print("✅ Libraries imported successfully")
except ImportError as e:
    print(f"❌ Missing library: {e}")
    sys.exit(1)

# Configuration
TICKERS = ["BBCA.JK", "TLKM.JK", "BBRI.JK", "ASII.JK", "UNVR.JK"]
END_DATE = datetime.now().strftime("%Y-%m-%d")
START_DATE = (datetime.now() - timedelta(days=180)).strftime("%Y-%m-%d")  # 6 bulan saja

print(f"\n📈 Analyzing {len(TICKERS)} Indonesian stocks")
print(f"📅 Period: {START_DATE} to {END_DATE}")
print("-" * 60)

# Step 1: Download data
print("\n1️⃣ DOWNLOADING DATA...")
print("-" * 40)

stock_data = {}
failed = []

for ticker in TICKERS:
    try:
        print(f"  Downloading {ticker}...", end=" ")
        
        # Use simpler download method
        data = yf.download(
            ticker,
            start=START_DATE,
            end=END_DATE,
            progress=False
        )
        
        if not data.empty and len(data) > 10:  # Minimal 10 data points
            stock_data[ticker] = data
            print(f"✅ {len(data)} rows")
        else:
            failed.append(ticker)
            print(f"❌ No data ({len(data) if not data.empty else 0} rows)")
            
    except Exception as e:
        failed.append(ticker)
        print(f"❌ Error: {str(e)[:50]}")

print(f"\n📊 Successfully downloaded: {len(stock_data)}/{len(TICKERS)} stocks")

if not stock_data:
    print("\n❌ No data downloaded. Trying with different tickers...")
    
    # Try with different tickers
    alt_tickers = ["AAPL", "GOOGL", "MSFT", "TSLA", "AMZN"]
    print(f"\n🔄 Trying with: {', '.join(alt_tickers)}")
    
    for ticker in alt_tickers:
        try:
            data = yf.download(ticker, period="3mo", progress=False)
            if not data.empty:
                stock_data[ticker] = data
                print(f"  ✅ {ticker}: {len(data)} rows")
        except:
            pass

# Step 2: Basic Analysis
if stock_data:
    print("\n2️⃣ BASIC ANALYSIS")
    print("-" * 40)
    
    results = []
    
    for ticker, data in stock_data.items():
        # Calculate basic metrics
        if 'Close' in data.columns and len(data) > 0:
            start_price = data['Close'].iloc[0]
            end_price = data['Close'].iloc[-1]
            total_return = ((end_price - start_price) / start_price) * 100
            
            # Daily returns
            daily_returns = data['Close'].pct_change() * 100
            avg_return = daily_returns.mean()
            volatility = daily_returns.std()
            
            results.append({
                'Ticker': ticker,
                'Start': round(start_price, 2),
                'End': round(end_price, 2),
                'Return_%': round(total_return, 2),
                'Avg_Daily_Return_%': round(avg_return, 4),
                'Volatility_%': round(volatility, 4),
                'Days': len(data)
            })
    
    # Display results
    if results:
        df_results = pd.DataFrame(results)
        print("\n📋 PERFORMANCE SUMMARY:")
        print(df_results.to_string(index=False))
        
        # Step 3: Visualization
        print("\n3️⃣ CREATING VISUALIZATIONS")
        print("-" * 40)
        
        try:
            # Create price comparison chart
            plt.figure(figsize=(14, 8))
            
            for i, (ticker, data) in enumerate(stock_data.items()):
                if 'Close' in data.columns:
                    plt.plot(data.index, data['Close'], label=ticker, linewidth=2)
            
            plt.title('Stock Price Comparison', fontsize=16, fontweight='bold')
            plt.xlabel('Date', fontsize=12)
            plt.ylabel('Price', fontsize=12)
            plt.legend(fontsize=10)
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            
            # Save and show
            plt.savefig('stock_prices.png', dpi=300, bbox_inches='tight')
            print("💾 Chart saved: stock_prices.png")
            plt.show()
            
            # Create returns bar chart
            plt.figure(figsize=(10, 6))
            tickers_list = [r['Ticker'] for r in results]
            returns_list = [r['Return_%'] for r in results]
            
            colors = ['green' if r >= 0 else 'red' for r in returns_list]
            bars = plt.bar(tickers_list, returns_list, color=colors, alpha=0.7)
            
            plt.title('Total Returns (%)', fontsize=14, fontweight='bold')
            plt.ylabel('Return %', fontsize=12)
            plt.grid(True, alpha=0.3, axis='y')
            
            # Add value labels
            for bar in bars:
                height = bar.get_height()
                plt.text(bar.get_x() + bar.get_width()/2., 
                        height + (0.5 if height >= 0 else -2),
                        f'{height:.1f}%', 
                        ha='center', va='bottom' if height >= 0 else 'top',
                        fontsize=10)
            
            plt.tight_layout()
            plt.savefig('stock_returns.png', dpi=300, bbox_inches='tight')
            print("💾 Chart saved: stock_returns.png")
            plt.show()
            
        except Exception as e:
            print(f"⚠️ Visualization error: {e}")
        
        # Step 4: Save data
        print("\n4️⃣ SAVING DATA")
        print("-" * 40)
        
        # Create data directory
        os.makedirs('data', exist_ok=True)
        os.makedirs('data/raw', exist_ok=True)
        
        for ticker, data in stock_data.items():
            filename = f"data/raw/{ticker}_{START_DATE}_{END_DATE}.csv"
            data.to_csv(filename)
            print(f"💾 Saved: {filename}")
        
        # Save results
        df_results.to_csv('data/analysis_results.csv', index=False)
        print("💾 Saved: data/analysis_results.csv")
        
        print("\n" + "="*60)
        print("✅ ANALYSIS COMPLETE!")
        print("="*60)
        
        print(f"\n📊 Summary:")
        print(f"  • Stocks analyzed: {len(stock_data)}")
        print(f"  • Period: {START_DATE} to {END_DATE}")
        print(f"  • Best performer: {df_results.loc[df_results['Return_%'].idxmax(), 'Ticker']}")
        print(f"  • Worst performer: {df_results.loc[df_results['Return_%'].idxmin(), 'Ticker']}")
        
        if failed:
            print(f"\n⚠️ Failed to download: {', '.join(failed)}")
        
        print(f"\n📁 Files created:")
        print(f"  • stock_prices.png")
        print(f"  • stock_returns.png")
        print(f"  • data/raw/*.csv")
        print(f"  • data/analysis_results.csv")

else:
    print("\n❌ No data available. Possible issues:")
    print("  1. Internet connection")
    print("  2. Yahoo Finance API issues")
    print("  3. Ticker symbols incorrect")
    print("\n🔧 Try running: python -c \"import yfinance as yf; data = yf.download('AAPL', period='1mo'); print(f'Rows: {len(data)}')\"")
#!/usr/bin/env python3
"""
Stock Analysis - Fixed and Working Version
"""
import sys
import os
from datetime import datetime, timedelta

print("="*60)
print("📊 STOCK ANALYSIS - WORKING VERSION")
print("="*60)

# Import libraries
try:
    import yfinance as yf
    import pandas as pd
    import matplotlib.pyplot as plt
    import numpy as np
    print("✅ Libraries imported successfully")
except ImportError as e:
    print(f"❌ Missing library: {e}")
    print("\n🔧 Install with: pip install yfinance pandas matplotlib numpy")
    sys.exit(1)

# Configuration - SIMPLE
TICKERS = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA"]  # US stocks dulu
PERIOD = "3mo"  # 3 months data

print(f"\n📈 Analyzing {len(TICKERS)} US stocks")
print(f"📅 Period: Last {PERIOD}")
print("-" * 60)

# Step 1: Download data
print("\n1️⃣ DOWNLOADING DATA...")
print("-" * 40)

stock_data = {}

for ticker in TICKERS:
    try:
        print(f"  📥 {ticker}...", end=" ")
        
        # Use PERIOD parameter (more reliable)
        data = yf.download(
            ticker,
            period=PERIOD,
            progress=False,
            auto_adjust=True
        )
        
        if not data.empty and len(data) > 5:
            stock_data[ticker] = data
            print(f"✅ {len(data)} rows")
            
            # Show sample
            if 'Close' in data.columns:
                first_close = data['Close'].iloc[0]
                last_close = data['Close'].iloc[-1]
                change_pct = ((last_close - first_close) / first_close) * 100
                print(f"     Price: ${first_close:.2f} → ${last_close:.2f} ({change_pct:.1f}%)")
        else:
            print(f"❌ No data")
            
    except Exception as e:
        print(f"❌ Error: {str(e)[:50]}")

if not stock_data:
    print("\n❌ No data downloaded. Trying alternative method...")
    
    # Try alternative method
    for ticker in TICKERS:
        try:
            print(f"  🔄 Trying Ticker.history() for {ticker}...")
            ticker_obj = yf.Ticker(ticker)
            data = ticker_obj.history(period=PERIOD)
            
            if not data.empty:
                stock_data[ticker] = data
                print(f"    ✅ {len(data)} rows")
        except:
            pass

if not stock_data:
    print("\n🚨 CRITICAL: Could not download any data")
    print("Possible issues:")
    print("  1. No internet connection")
    print("  2. Yahoo Finance API blocked")
    print("  3. Firewall/VPN issues")
    print("\n💡 Try: python -c \"import yfinance as yf; print(yf.__version__)\"")
    sys.exit(1)

print(f"\n📊 Successfully downloaded {len(stock_data)}/{len(TICKERS)} stocks")

# Step 2: Basic Analysis
print("\n2️⃣ BASIC ANALYSIS")
print("-" * 40)

results = []

for ticker, data in stock_data.items():
    if 'Close' in data.columns and len(data) > 0:
        # Calculate basic metrics
        start_price = data['Close'].iloc[0]
        end_price = data['Close'].iloc[-1]
        total_return = ((end_price - start_price) / start_price) * 100
        
        # Daily returns and volatility
        daily_returns = data['Close'].pct_change() * 100
        avg_daily_return = daily_returns.mean()
        volatility = daily_returns.std()
        
        # Simple moving averages
        sma_20 = data['Close'].rolling(window=20).mean().iloc[-1] if len(data) >= 20 else None
        
        results.append({
            'Ticker': ticker,
            'Start': f"${start_price:.2f}",
            'End': f"${end_price:.2f}",
            'Return%': f"{total_return:.2f}",
            'Avg Daily%': f"{avg_daily_return:.3f}",
            'Volatility%': f"{volatility:.3f}",
            'SMA_20': f"${sma_20:.2f}" if sma_20 else "N/A",
            'Days': len(data)
        })

# Display results
if results:
    print("\n📋 PERFORMANCE SUMMARY:")
    print("-" * 70)
    
    df_results = pd.DataFrame(results)
    print(df_results.to_string(index=False))
    
    # Find best and worst
    returns = [float(r['Return%']) for r in results]
    best_idx = returns.index(max(returns))
    worst_idx = returns.index(min(returns))
    
    print(f"\n🏆 Best performer: {results[best_idx]['Ticker']} ({results[best_idx]['Return%']}%)")
    print(f"📉 Worst performer: {results[worst_idx]['Ticker']} ({results[worst_idx]['Return%']}%)")
    
    # Step 3: Visualization
    print("\n3️⃣ CREATING VISUALIZATIONS")
    print("-" * 40)
    
    try:
        # Chart 1: Price Comparison
        plt.figure(figsize=(14, 7))
        
        colors = plt.cm.Set3(np.linspace(0, 1, len(stock_data)))
        
        for i, (ticker, data) in enumerate(stock_data.items()):
            if 'Close' in data.columns:
                plt.plot(data.index, data['Close'], 
                        label=ticker, 
                        linewidth=2,
                        color=colors[i])
        
        plt.title('Stock Price Comparison', fontsize=16, fontweight='bold')
        plt.xlabel('Date', fontsize=12)
        plt.ylabel('Price ($)', fontsize=12)
        plt.legend(fontsize=10)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        # Save
        plt.savefig('stock_prices.png', dpi=300, bbox_inches='tight')
        print("💾 Chart 1 saved: stock_prices.png")
        plt.show()
        
        # Chart 2: Returns Bar Chart
        plt.figure(figsize=(10, 6))
        
        tickers = [r['Ticker'] for r in results]
        returns_values = [float(r['Return%']) for r in results]
        
        # Color bars: green for positive, red for negative
        bar_colors = ['green' if r >= 0 else 'red' for r in returns_values]
        
        bars = plt.bar(tickers, returns_values, color=bar_colors, alpha=0.7)
        plt.title('Total Returns (%)', fontsize=14, fontweight='bold')
        plt.ylabel('Return %', fontsize=12)
        plt.grid(True, alpha=0.3, axis='y')
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., 
                    height + (0.3 if height >= 0 else -0.8),
                    f'{height:.1f}%', 
                    ha='center', va='bottom' if height >= 0 else 'top',
                    fontsize=10, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig('stock_returns.png', dpi=300, bbox_inches='tight')
        print("💾 Chart 2 saved: stock_returns.png")
        plt.show()
        
        # Chart 3: Correlation Heatmap (if multiple stocks)
        if len(stock_data) >= 2:
            # Create DataFrame of closing prices
            close_prices = pd.DataFrame()
            
            for ticker, data in stock_data.items():
                if 'Close' in data.columns:
                    close_prices[ticker] = data['Close']
            
            if len(close_prices.columns) >= 2:
                # Calculate correlation
                correlation = close_prices.corr()
                
                plt.figure(figsize=(8, 6))
                plt.imshow(correlation, cmap='coolwarm', aspect='auto', vmin=-1, vmax=1)
                plt.colorbar(label='Correlation')
                plt.title('Correlation Matrix', fontsize=14, fontweight='bold')
                
                # Set ticks
                plt.xticks(range(len(correlation.columns)), correlation.columns, rotation=45)
                plt.yticks(range(len(correlation.columns)), correlation.columns)
                
                # Add values
                for i in range(len(correlation.columns)):
                    for j in range(len(correlation.columns)):
                        plt.text(j, i, f'{correlation.iloc[i, j]:.2f}',
                                ha='center', va='center', color='black')
                
                plt.tight_layout()
                plt.savefig('correlation_matrix.png', dpi=300, bbox_inches='tight')
                print("💾 Chart 3 saved: correlation_matrix.png")
                plt.show()
        
    except Exception as e:
        print(f"⚠️ Visualization error (matplotlib might not be installed properly): {e}")
        print("   Install with: pip install matplotlib")
    
    # Step 4: Save data
    print("\n4️⃣ SAVING DATA")
    print("-" * 40)
    
    # Create directories
    os.makedirs('data', exist_ok=True)
    os.makedirs('data/raw', exist_ok=True)
    os.makedirs('reports', exist_ok=True)
    
    # Save raw data
    for ticker, data in stock_data.items():
        filename = f"data/raw/{ticker}_{PERIOD}.csv"
        data.to_csv(filename)
        print(f"💾 Raw data: {filename}")
    
    # Save analysis results
    df_results.to_csv('reports/analysis_results.csv', index=False)
    print("💾 Analysis results: reports/analysis_results.csv")
    
    # Generate simple report
    report_file = 'reports/summary_report.txt'
    with open(report_file, 'w') as f:
        f.write("="*60 + "\n")
        f.write("STOCK ANALYSIS REPORT\n")
        f.write("="*60 + "\n\n")
        
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Period: Last {PERIOD}\n")
        f.write(f"Stocks analyzed: {len(stock_data)}\n\n")
        
        f.write("PERFORMANCE SUMMARY:\n")
        f.write("-"*40 + "\n")
        f.write(df_results.to_string(index=False) + "\n\n")
        
        f.write("RECOMMENDATIONS:\n")
        f.write("-"*40 + "\n")
        f.write(f"1. Best performer: {results[best_idx]['Ticker']} ({results[best_idx]['Return%']}%)\n")
        f.write(f"2. Most volatile: {max(results, key=lambda x: float(x['Volatility%']))['Ticker']}\n")
        f.write(f"3. Total days analyzed: {sum([r['Days'] for r in results])}\n\n")
        
        f.write("NOTE: Past performance doesn't guarantee future results.\n")
    
    print(f"💾 Report: {report_file}")
    
    # Step 5: Summary
    print("\n" + "="*60)
    print("✅ ANALYSIS COMPLETE!")
    print("="*60)
    
    print(f"\n📊 SUMMARY:")
    print(f"  • Stocks analyzed: {len(stock_data)}")
    print(f"  • Period: Last {PERIOD}")
    print(f"  • Date range: Varies by stock")
    print(f"  • Total trading days analyzed: {sum([r['Days'] for r in results])}")
    
    avg_return = np.mean([float(r['Return%']) for r in results])
    print(f"  • Average return: {avg_return:.2f}%")
    
    print(f"\n📁 FILES CREATED:")
    print(f"  • Charts: stock_prices.png, stock_returns.png")
    print(f"  • Data: data/raw/*.csv")
    print(f"  • Results: reports/analysis_results.csv")
    print(f"  • Report: reports/summary_report.txt")
    
    print(f"\n🚀 NEXT STEPS:")
    print(f"  1. Check the reports/ folder")
    print(f"  2. Modify TICKERS list in main_fixed.py")
    print(f"  3. Run again with different stocks")
    
else:
    print("\n❌ No results to display")

print("\n" + "="*60)

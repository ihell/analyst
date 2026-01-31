"""
Main script untuk menjalankan analisis saham
"""
import sys
import os
from datetime import datetime

# Add src to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

# Import modules
from data_fetcher import StockDataFetcher
from data_analyzer import StockAnalyzer
from visualizer import StockVisualizer
from report_generator import ReportGenerator

# Import config
try:
    from config import TICKERS, START_DATE, END_DATE, PATHS
except ImportError:
    print("❌ config.py not found. Creating default config...")
    
    # Default config
    TICKERS = ["BBCA.JK", "TLKM.JK", "BBRI.JK", "ASII.JK"]
    END_DATE = datetime.now().strftime("%Y-%m-%d")
    START_DATE = (datetime.now() - pd.Timedelta(days=365)).strftime("%Y-%m-%d")
    PATHS = {
        'data_raw': 'data/raw',
        'data_processed': 'data/processed',
        'reports': 'reports'
    }

def main():
    """Main function"""
    print("="*60)
    print("🚀 STOCK DATA ANALYSIS PROJECT")
    print("="*60)
    
    print(f"\n📊 Stocks to analyze: {', '.join(TICKERS)}")
    print(f"📅 Period: {START_DATE} to {END_DATE}")
    print("-" * 60)
    
    # Step 1: Fetch data
    print("\n1️⃣ STEP 1: FETCHING DATA")
    print("-" * 40)
    
    fetcher = StockDataFetcher()
    raw_data = fetcher.fetch_multiple_stocks(TICKERS, START_DATE, END_DATE)
    
    if not raw_data:
        print("❌ No data fetched. Exiting...")
        return
    
    # Save raw data
    fetcher.save_data(raw_data, PATHS['data_raw'])
    
    # Step 2: Analyze data
    print("\n2️⃣ STEP 2: ANALYZING DATA")
    print("-" * 40)
    
    analyzer = StockAnalyzer()
    analyzed_data = {}
    
    for ticker, data in raw_data.items():
        analyzed_data[ticker] = analyzer.analyze_stock(data, ticker)
    
    # Step 3: Compare stocks
    print("\n3️⃣ STEP 3: COMPARING STOCKS")
    print("-" * 40)
    
    comparison_df = analyzer.compare_stocks(analyzed_data)
    
    if not comparison_df.empty:
        print("\n📈 Performance Comparison:")
        print("-" * 40)
        
        # Display top performers
        if 'total_return_%' in comparison_df.columns:
            top_3 = comparison_df.nlargest(3, 'total_return_%')[['ticker', 'total_return_%']]
            print("🏆 Top 3 Performers:")
            for _, row in top_3.iterrows():
                print(f"  {row['ticker']}: {row['total_return_%']:.2f}%")
        
        print("\n📋 Full Comparison Table:")
        print(comparison_df.round(3).to_string(index=False))
    
    # Step 4: Visualize
    print("\n4️⃣ STEP 4: CREATING VISUALIZATIONS")
    print("-" * 40)
    
    visualizer = StockVisualizer()
    
    # Create comparison dashboard
    print("📊 Creating comparison dashboard...")
    visualizer.plot_price_comparison(analyzed_data, 
                                    save_path=f"{PATHS['reports']}/dashboard.png")
    
    # Create individual technical analysis
    for ticker, data in analyzed_data.items():
        print(f"📈 Creating technical analysis for {ticker}...")
        visualizer.plot_technical_analysis(data, ticker,
                                          save_path=f"{PATHS['reports']}/{ticker}_technical.png")
    
    # Create comparison chart
    if not comparison_df.empty:
        visualizer.plot_comparison_chart(comparison_df)
    
    # Step 5: Generate reports
    print("\n5️⃣ STEP 5: GENERATING REPORTS")
    print("-" * 40)
    
    report_gen = ReportGenerator(PATHS['reports'])
    
    # Generate text report
    report_gen.generate_text_report(comparison_df, analyzed_data)
    
    # Generate CSV report
    report_gen.generate_csv_report(comparison_df)
    
    # Step 6: Save processed data
    print("\n6️⃣ STEP 6: SAVING PROCESSED DATA")
    print("-" * 40)
    
    for ticker, data in analyzed_data.items():
        filename = f"{PATHS['data_processed']}/{ticker}_analyzed.csv"
        data.to_csv(filename)
        print(f"💾 Saved: {filename}")
    
    # Final summary
    print("\n" + "="*60)
    print("✅ ANALYSIS COMPLETE!")
    print("="*60)
    
    summary = report_gen.generate_summary(analyzed_data)
    
    print(f"\n📊 SUMMARY:")
    print(f"  • Stocks analyzed: {summary['total_stocks']}")
    print(f"  • Date: {summary['analysis_date']}")
    
    if 'avg_total_return_%' in summary:
        print(f"  • Average return: {summary['avg_total_return_%']:.2f}%")
    
    print(f"\n📁 Files created:")
    print(f"  • Data: data/raw/, data/processed/")
    print(f"  • Reports: reports/")
    print(f"  • Visualizations: reports/*.png")
    
    print(f"\n🚀 Next steps:")
    print("  1. Check the reports/ folder for analysis results")
    print("  2. Modify config.py to analyze different stocks")
    print("  3. Run notebooks/ for interactive analysis")

if __name__ == "__main__":
    # Import pandas for date calculation if config not available
    try:
        import pandas as pd
    except ImportError:
        print("❌ pandas not installed. Install with: pip install pandas")
        sys.exit(1)
    
    main()
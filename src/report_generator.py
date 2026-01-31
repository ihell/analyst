"""
Module untuk generate report
"""
import pandas as pd
import numpy as np
from datetime import datetime
import os

class ReportGenerator:
    """Class untuk generate report"""
    
    def __init__(self, report_dir: str = "reports"):
        self.report_dir = report_dir
        os.makedirs(report_dir, exist_ok=True)
    
    def generate_text_report(self, comparison_df: pd.DataFrame, stock_data: dict):
        """Generate text report"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = f"{self.report_dir}/stock_analysis_report_{timestamp}.txt"
        
        with open(report_file, 'w') as f:
            f.write("="*60 + "\n")
            f.write("STOCK ANALYSIS REPORT\n")
            f.write("="*60 + "\n\n")
            
            f.write(f"Report generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Number of stocks analyzed: {len(stock_data)}\n\n")
            
            # Summary
            f.write("EXECUTIVE SUMMARY\n")
            f.write("-"*40 + "\n")
            
            if not comparison_df.empty:
                # Find best and worst performers
                if 'total_return_%' in comparison_df.columns:
                    best = comparison_df.loc[comparison_df['total_return_%'].idxmax()]
                    worst = comparison_df.loc[comparison_df['total_return_%'].idxmin()]
                    
                    f.write(f"Best Performer: {best['ticker']} ({best['total_return_%']:.2f}%)\n")
                    f.write(f"Worst Performer: {worst['ticker']} ({worst['total_return_%']:.2f}%)\n")
                
                f.write(f"\nAverage Return: {comparison_df['total_return_%'].mean():.2f}%\n")
            
            # Detailed analysis
            f.write("\n\nDETAILED ANALYSIS\n")
            f.write("-"*40 + "\n")
            
            for ticker, df in stock_data.items():
                metrics = df.attrs.get('metrics', {})
                
                if metrics:
                    f.write(f"\n{ticker}:\n")
                    f.write(f"  Total Return: {metrics.get('total_return_%', 'N/A'):.2f}%\n")
                    f.write(f"  Sharpe Ratio: {metrics.get('sharpe_ratio', 'N/A'):.3f}\n")
                    f.write(f"  Max Drawdown: {metrics.get('max_drawdown_%', 'N/A'):.2f}%\n")
                    f.write(f"  Win Rate: {metrics.get('win_rate_%', 'N/A'):.1f}%\n")
                    f.write(f"  Volatility: {metrics.get('daily_volatility_%', 'N/A'):.2f}%\n")
                    f.write(f"  Trading Days: {metrics.get('total_days', 'N/A')}\n")
            
            # Recommendations
            f.write("\n\nRECOMMENDATIONS\n")
            f.write("-"*40 + "\n")
            
            if not comparison_df.empty:
                # Sort by Sharpe Ratio (risk-adjusted return)
                if 'sharpe_ratio' in comparison_df.columns:
                    top_sharpe = comparison_df.nlargest(3, 'sharpe_ratio')
                    f.write("\nTop 3 by Risk-Adjusted Return (Sharpe Ratio):\n")
                    for _, row in top_sharpe.iterrows():
                        f.write(f"  {row['ticker']}: {row['sharpe_ratio']:.3f}\n")
                
                # Sort by total return
                if 'total_return_%' in comparison_df.columns:
                    top_return = comparison_df.nlargest(3, 'total_return_%')
                    f.write("\nTop 3 by Total Return:\n")
                    for _, row in top_return.iterrows():
                        f.write(f"  {row['ticker']}: {row['total_return_%']:.2f}%\n")
            
            # Risk warning
            f.write("\n\nRISK WARNING\n")
            f.write("-"*40 + "\n")
            f.write("• Past performance doesn't guarantee future results\n")
            f.write("• Stock investments carry risks\n")
            f.write("• Diversify your portfolio\n")
            f.write("• Consult with financial advisor if needed\n")
        
        print(f"📋 Text report saved: {report_file}")
        return report_file
    
    def generate_csv_report(self, comparison_df: pd.DataFrame):
        """Generate CSV report"""
        if comparison_df.empty:
            print("❌ No data for CSV report")
            return None
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_file = f"{self.report_dir}/stock_analysis_{timestamp}.csv"
        
        comparison_df.to_csv(csv_file, index=False)
        print(f"📊 CSV report saved: {csv_file}")
        
        return csv_file
    
    def generate_summary(self, stock_data: dict):
        """Generate summary statistics"""
        summary = {
            'total_stocks': len(stock_data),
            'analysis_date': datetime.now().strftime('%Y-%m-%d'),
            'stocks_analyzed': list(stock_data.keys())
        }
        
        # Collect all metrics
        all_metrics = []
        for ticker, df in stock_data.items():
            metrics = df.attrs.get('metrics', {}).copy()
            metrics['ticker'] = ticker
            all_metrics.append(metrics)
        
        if all_metrics:
            metrics_df = pd.DataFrame(all_metrics)
            
            # Calculate averages
            numeric_cols = metrics_df.select_dtypes(include=[np.number]).columns
            
            for col in numeric_cols:
                if col != 'ticker':
                    avg_value = metrics_df[col].mean()
                    summary[f'avg_{col}'] = round(avg_value, 4)
        
        return summary
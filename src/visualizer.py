"""
Module untuk visualisasi data saham
"""
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from typing import Dict
import warnings
warnings.filterwarnings('ignore')

class StockVisualizer:
    """Class untuk visualisasi"""
    
    def __init__(self):
        plt.style.use('seaborn-v0_8-darkgrid')
        self.colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
    
    def plot_price_comparison(self, stock_data: Dict[str, pd.DataFrame], save_path: str = None):
        """Plot perbandingan harga saham"""
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # Plot 1: Price comparison
        ax1 = axes[0, 0]
        for i, (ticker, df) in enumerate(stock_data.items()):
            if 'Close' in df.columns:
                ax1.plot(df.index, df['Close'], label=ticker, 
                        color=self.colors[i % len(self.colors)], linewidth=2)
        ax1.set_title('Stock Price Comparison', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Date')
        ax1.set_ylabel('Price (IDR)')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Plot 2: Cumulative returns
        ax2 = axes[0, 1]
        for i, (ticker, df) in enumerate(stock_data.items()):
            if 'Cumulative_Return' in df.columns:
                ax2.plot(df.index, df['Cumulative_Return'] * 100, label=ticker,
                        color=self.colors[i % len(self.colors)], linewidth=2)
        ax2.set_title('Cumulative Returns', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Date')
        ax2.set_ylabel('Return (%)')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        # Plot 3: Volume comparison
        ax3 = axes[1, 0]
        for i, (ticker, df) in enumerate(list(stock_data.items())[:3]):  # Max 3
            if 'Volume' in df.columns:
                ax3.plot(df.index, df['Volume'], label=ticker, alpha=0.7,
                        color=self.colors[i % len(self.colors)])
        ax3.set_title('Trading Volume', fontsize=14, fontweight='bold')
        ax3.set_xlabel('Date')
        ax3.set_ylabel('Volume')
        ax3.legend()
        ax3.grid(True, alpha=0.3)
        
        # Plot 4: Returns distribution
        ax4 = axes[1, 1]
        for i, (ticker, df) in enumerate(list(stock_data.items())[:3]):  # Max 3
            if 'Daily_Return' in df.columns:
                returns = df['Daily_Return'].dropna()
                ax4.hist(returns, bins=30, alpha=0.5, label=ticker,
                        color=self.colors[i % len(self.colors)])
        ax4.set_title('Daily Returns Distribution', fontsize=14, fontweight='bold')
        ax4.set_xlabel('Daily Return (%)')
        ax4.set_ylabel('Frequency')
        ax4.legend()
        ax4.grid(True, alpha=0.3)
        
        plt.suptitle('STOCK ANALYSIS DASHBOARD', fontsize=16, fontweight='bold')
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"💾 Dashboard saved: {save_path}")
        
        plt.show()
    
    def plot_technical_analysis(self, df: pd.DataFrame, ticker: str, save_path: str = None):
        """Plot analisis teknikal untuk satu saham"""
        fig, axes = plt.subplots(3, 2, figsize=(15, 12))
        
        # Plot 1: Price with moving averages
        ax1 = axes[0, 0]
        ax1.plot(df.index, df['Close'], label='Close Price', linewidth=2, color='blue')
        
        # Plot moving averages
        for window in [20, 50, 200]:
            col = f'SMA_{window}'
            if col in df.columns:
                ax1.plot(df.index, df[col], label=f'SMA {window}', linewidth=1.5, alpha=0.7)
        
        ax1.set_title(f'{ticker} - Price & Moving Averages', fontsize=12, fontweight='bold')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Plot 2: RSI
        ax2 = axes[0, 1]
        if 'RSI' in df.columns:
            ax2.plot(df.index, df['RSI'], linewidth=2, color='purple')
            ax2.axhline(y=70, color='red', linestyle='--', alpha=0.7, label='Overbought')
            ax2.axhline(y=30, color='green', linestyle='--', alpha=0.7, label='Oversold')
            ax2.fill_between(df.index, 30, 70, alpha=0.1, color='gray')
            ax2.set_title('RSI (14)', fontsize=12, fontweight='bold')
            ax2.legend()
            ax2.grid(True, alpha=0.3)
        
        # Plot 3: MACD
        ax3 = axes[1, 0]
        if all(col in df.columns for col in ['MACD', 'MACD_Signal', 'MACD_Histogram']):
            ax3.plot(df.index, df['MACD'], label='MACD', linewidth=1.5, color='blue')
            ax3.plot(df.index, df['MACD_Signal'], label='Signal', linewidth=1.5, color='red')
            ax3.bar(df.index, df['MACD_Histogram'], label='Histogram', alpha=0.5, color='gray')
            ax3.set_title('MACD', fontsize=12, fontweight='bold')
            ax3.legend()
            ax3.grid(True, alpha=0.3)
        
        # Plot 4: Bollinger Bands
        ax4 = axes[1, 1]
        if all(col in df.columns for col in ['Close', 'BB_Upper', 'BB_Middle', 'BB_Lower']):
            ax4.plot(df.index, df['Close'], label='Close', linewidth=1.5, color='blue')
            ax4.plot(df.index, df['BB_Upper'], label='Upper', linewidth=1, color='red', alpha=0.7)
            ax4.plot(df.index, df['BB_Middle'], label='Middle', linewidth=1, color='black', alpha=0.7)
            ax4.plot(df.index, df['BB_Lower'], label='Lower', linewidth=1, color='green', alpha=0.7)
            ax4.fill_between(df.index, df['BB_Upper'], df['BB_Lower'], alpha=0.1, color='gray')
            ax4.set_title('Bollinger Bands', fontsize=12, fontweight='bold')
            ax4.legend()
            ax4.grid(True, alpha=0.3)
        
        # Plot 5: Volatility
        ax5 = axes[2, 0]
        volatility_cols = [col for col in df.columns if 'Volatility' in col]
        if volatility_cols:
            for col in volatility_cols[:2]:
                ax5.plot(df.index, df[col], label=col)
            ax5.set_title('Volatility', fontsize=12, fontweight='bold')
            ax5.legend()
            ax5.grid(True, alpha=0.3)
        
        # Plot 6: Daily Returns
        ax6 = axes[2, 1]
        if 'Daily_Return' in df.columns:
            returns = df['Daily_Return'].dropna()
            ax6.hist(returns, bins=30, edgecolor='black', alpha=0.7)
            ax6.axvline(returns.mean(), color='red', linestyle='--', 
                       linewidth=2, label=f'Mean: {returns.mean():.2f}%')
            ax6.set_title('Daily Returns Distribution', fontsize=12, fontweight='bold')
            ax6.legend()
            ax6.grid(True, alpha=0.3)
        
        plt.suptitle(f'TECHNICAL ANALYSIS: {ticker}', fontsize=16, fontweight='bold')
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def plot_comparison_chart(self, comparison_df: pd.DataFrame):
        """Plot chart perbandingan metrics"""
        if comparison_df.empty:
            print("❌ No comparison data available")
            return
        
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # Plot 1: Total Returns
        ax1 = axes[0, 0]
        if 'total_return_%' in comparison_df.columns:
            bars = ax1.bar(comparison_df['ticker'], comparison_df['total_return_%'])
            ax1.set_title('Total Returns', fontsize=14, fontweight='bold')
            ax1.set_ylabel('Return (%)')
            
            # Color bars based on value
            for i, bar in enumerate(bars):
                if comparison_df['total_return_%'].iloc[i] >= 0:
                    bar.set_color('green')
                else:
                    bar.set_color('red')
            
            # Add value labels
            for i, v in enumerate(comparison_df['total_return_%']):
                ax1.text(i, v + (0.5 if v >= 0 else -2), f'{v:.1f}%', 
                        ha='center', va='bottom' if v >= 0 else 'top')
        
        # Plot 2: Sharpe Ratio
        ax2 = axes[0, 1]
        if 'sharpe_ratio' in comparison_df.columns:
            bars = ax2.bar(comparison_df['ticker'], comparison_df['sharpe_ratio'])
            ax2.set_title('Sharpe Ratio', fontsize=14, fontweight='bold')
            ax2.set_ylabel('Sharpe Ratio')
            
            # Add value labels
            for i, v in enumerate(comparison_df['sharpe_ratio']):
                ax2.text(i, v + 0.02, f'{v:.2f}', ha='center', va='bottom')
        
        # Plot 3: Volatility
        ax3 = axes[1, 0]
        if 'daily_volatility_%' in comparison_df.columns:
            ax3.bar(comparison_df['ticker'], comparison_df['daily_volatility_%'], color='orange')
            ax3.set_title('Daily Volatility', fontsize=14, fontweight='bold')
            ax3.set_ylabel('Volatility (%)')
        
        # Plot 4: Win Rate
        ax4 = axes[1, 1]
        if 'win_rate_%' in comparison_df.columns:
            ax4.bar(comparison_df['ticker'], comparison_df['win_rate_%'], color='purple')
            ax4.set_title('Win Rate', fontsize=14, fontweight='bold')
            ax4.set_ylabel('Win Rate (%)')
            ax4.set_ylim([0, 100])
        
        plt.suptitle('STOCKS COMPARISON', fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.show()
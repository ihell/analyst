"""
Module untuk mengambil data saham dari Yahoo Finance
"""
import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import time
from typing import Dict, List, Optional
import warnings
warnings.filterwarnings('ignore')

class StockDataFetcher:
    """Class untuk mengambil data saham"""
    
    def __init__(self, max_retries: int = 3, retry_delay: int = 2):
        self.max_retries = max_retries
        self.retry_delay = retry_delay
    
    def fetch_stock_data(self, ticker: str, start_date: str, 
                        end_date: str, interval: str = "1d") -> Optional[pd.DataFrame]:
        """
        Fetch data untuk satu saham
        
        Args:
            ticker: Kode saham
            start_date: Tanggal mulai (YYYY-MM-DD)
            end_date: Tanggal akhir (YYYY-MM-DD)
            interval: Interval data
            
        Returns:
            DataFrame dengan data saham
        """
        for attempt in range(self.max_retries):
            try:
                print(f"  📥 {ticker} (attempt {attempt + 1})...", end=" ")
                
                # Download data
                df = yf.download(
                    ticker,
                    start=start_date,
                    end=end_date,
                    interval=interval,
                    progress=False,
                    auto_adjust=True
                )
                
                if df.empty:
                    print("❌ No data")
                    return None
                
                # Reset index untuk Date sebagai kolom
                df = df.reset_index()
                
                # Rename columns if needed
                if 'Date' not in df.columns and 'Datetime' in df.columns:
                    df = df.rename(columns={'Datetime': 'Date'})
                
                print(f"✅ {len(df)} rows")
                return df.set_index('Date')
                
            except Exception as e:
                print(f"❌ Error: {str(e)[:50]}")
                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay)
        
        return None
    
    def fetch_multiple_stocks(self, tickers: List[str], start_date: str, 
                             end_date: str, interval: str = "1d") -> Dict[str, pd.DataFrame]:
        """
        Fetch data untuk multiple saham
        
        Args:
            tickers: List kode saham
            start_date: Tanggal mulai
            end_date: Tanggal akhir
            interval: Interval data
            
        Returns:
            Dictionary {ticker: DataFrame}
        """
        print(f"\n📊 FETCHING DATA FOR {len(tickers)} STOCKS")
        print(f"📅 Period: {start_date} to {end_date}")
        print("-" * 50)
        
        stock_data = {}
        
        for ticker in tickers:
            data = self.fetch_stock_data(ticker, start_date, end_date, interval)
            if data is not None:
                stock_data[ticker] = data
        
        print(f"\n✅ Successfully fetched {len(stock_data)}/{len(tickers)} stocks")
        return stock_data
    
    def get_stock_info(self, ticker: str) -> Dict:
        """
        Ambil informasi dasar saham
        
        Args:
            ticker: Kode saham
            
        Returns:
            Dictionary dengan informasi
        """
        try:
            stock = yf.Ticker(ticker)
            info = stock.info
            
            # Extract important info
            stock_info = {
                'ticker': ticker,
                'name': info.get('longName', info.get('shortName', ticker)),
                'sector': info.get('sector', 'Unknown'),
                'industry': info.get('industry', 'Unknown'),
                'market_cap': info.get('marketCap', 0),
                'currency': info.get('currency', 'IDR'),
                'current_price': info.get('currentPrice', info.get('regularMarketPrice', 0)),
                'day_high': info.get('dayHigh', 0),
                'day_low': info.get('dayLow', 0),
                'volume': info.get('volume', 0),
                'avg_volume': info.get('averageVolume', 0),
                'pe_ratio': info.get('trailingPE', 0),
                'pb_ratio': info.get('priceToBook', 0),
                'dividend_yield': info.get('dividendYield', 0),
                'fifty_two_week_high': info.get('fiftyTwoWeekHigh', 0),
                'fifty_two_week_low': info.get('fiftyTwoWeekLow', 0),
            }
            
            return stock_info
            
        except Exception as e:
            return {'ticker': ticker, 'error': str(e)}
    
    def save_data(self, stock_data: Dict[str, pd.DataFrame], base_path: str = "data/raw"):
        """
        Simpan data ke CSV
        
        Args:
            stock_data: Dictionary data saham
            base_path: Path untuk menyimpan
        """
        import os
        
        for ticker, data in stock_data.items():
            filename = f"{base_path}/{ticker}_{datetime.now().strftime('%Y%m%d')}.csv"
            data.to_csv(filename)
            print(f"  💾 Saved: {filename}")
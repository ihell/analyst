import pandas as pd
import yfinance as yf
import time
from typing import Optional, Dict, List
import logging
import os

logger = logging.getLogger(__name__)


class StockDataFetcher:
    """Fetch stock data dari yfinance"""
    
    def __init__(self, max_retries: int = 3, retry_delay: int = 2):
        """
        Initialize fetcher
        
        Args:
            max_retries: Maksimal percobaan fetch
            retry_delay: Delay antar percobaan (detik)
        """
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
                
                # Download data - gunakan parameter yang lebih sederhana
                df = yf.download(
                    ticker,
                    start=start_date,
                    end=end_date,
                    progress=False,
                    auto_adjust=False
                )
                
                if df.empty:
                    print("❌ No data")
                    return None
                
                print(f"✅ {len(df)} rows")
                return df
                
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
            Dictionary dengan key=ticker, value=DataFrame
        """
        data = {}
        
        for ticker in tickers:
            df = self.fetch_stock_data(ticker, start_date, end_date, interval)
            if df is not None:
                data[ticker] = df
        
        return data
    
    def save_data(self, data: Dict[str, pd.DataFrame], save_path: str) -> None:
        """
        Save fetched data to CSV
        
        Args:
            data: Dictionary dengan stock data
            save_path: Path untuk menyimpan file
        """
        os.makedirs(save_path, exist_ok=True)
        
        for ticker, df in data.items():
            filename = os.path.join(save_path, f"{ticker}_raw.csv")
            df.to_csv(filename)
            print(f"💾 Saved: {filename}")

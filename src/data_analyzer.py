"""
Module untuk analisis data saham
"""
import pandas as pd
import numpy as np
from typing import Dict, List, Tuple
import warnings
warnings.filterwarnings('ignore')

class StockAnalyzer:
    """Class untuk analisis data saham"""
    
    def __init__(self):
        pass
    
    def calculate_returns(self, df: pd.DataFrame) -> pd.DataFrame:
        """Hitung berbagai jenis return"""
        df = df.copy()
        
        # Pastikan ada kolom Close
        if 'Close' not in df.columns:
            raise ValueError(f"DataFrame must have 'Close' column. Available: {df.columns.tolist()}")
        
        # Daily returns
        df['Daily_Return'] = df['Close'].pct_change() * 100
        
        # Cumulative returns
        df['Cumulative_Return'] = (1 + df['Daily_Return']/100).cumprod() - 1
        
        return df
    
    def calculate_moving_averages(self, df: pd.DataFrame, windows: List[int] = None) -> pd.DataFrame:
        """Hitung moving averages"""
        df = df.copy()
        
        if windows is None:
            windows = [5, 10, 20, 50, 200]
        
        for window in windows:
            df[f'SMA_{window}'] = df['Close'].rolling(window=window).mean()
            df[f'EMA_{window}'] = df['Close'].ewm(span=window, adjust=False).mean()
        
        return df
    
    def calculate_rsi(self, df: pd.DataFrame, period: int = 14) -> pd.DataFrame:
        """Hitung RSI"""
        df = df.copy()
        
        if 'Daily_Return' not in df.columns:
            df = self.calculate_returns(df)
        
        # Calculate gains and losses
        delta = df['Close'].diff()
        gain = delta.where(delta > 0, 0)
        loss = -delta.where(delta < 0, 0)
        
        # Calculate average gain and loss
        avg_gain = gain.rolling(window=period).mean()
        avg_loss = loss.rolling(window=period).mean()
        
        # Calculate RS and RSI
        rs = avg_gain / avg_loss
        df['RSI'] = 100 - (100 / (1 + rs))
        
        return df
    
    def calculate_macd(self, df: pd.DataFrame, fast: int = 12, slow: int = 26, signal: int = 9) -> pd.DataFrame:
        """Hitung MACD"""
        df = df.copy()
        
        # Calculate EMAs
        ema_fast = df['Close'].ewm(span=fast, adjust=False).mean()
        ema_slow = df['Close'].ewm(span=slow, adjust=False).mean()
        
        # Calculate MACD
        df['MACD'] = ema_fast - ema_slow
        df['MACD_Signal'] = df['MACD'].ewm(span=signal, adjust=False).mean()
        df['MACD_Histogram'] = df['MACD'] - df['MACD_Signal']
        
        return df
    
    def calculate_bollinger_bands(self, df: pd.DataFrame, window: int = 20, num_std: int = 2) -> pd.DataFrame:
        """Hitung Bollinger Bands"""
        df = df.copy()
        
        # Calculate middle band (SMA)
        df['BB_Middle'] = df['Close'].rolling(window=window).mean()
        
        # Calculate standard deviation
        rolling_std = df['Close'].rolling(window=window).std()
        
        # Calculate bands
        df['BB_Upper'] = df['BB_Middle'] + (rolling_std * num_std)
        df['BB_Lower'] = df['BB_Middle'] - (rolling_std * num_std)
        
        # Calculate %B
        df['BB_%B'] = (df['Close'] - df['BB_Lower']) / (df['BB_Upper'] - df['BB_Lower'])
        
        return df
    
    def calculate_volatility(self, df: pd.DataFrame) -> pd.DataFrame:
        """Hitung volatility metrics"""
        df = df.copy()
        
        if 'Daily_Return' not in df.columns:
            df = self.calculate_returns(df)
        
        # Rolling volatility
        df['Volatility_20d'] = df['Daily_Return'].rolling(window=20).std()
        df['Volatility_30d'] = df['Daily_Return'].rolling(window=30).std()
        
        # True Range and ATR
        high_low = df['High'] - df['Low']
        high_close = np.abs(df['High'] - df['Close'].shift())
        low_close = np.abs(df['Low'] - df['Close'].shift())
        
        true_range = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
        df['ATR_14'] = true_range.rolling(window=14).mean()
        
        return df
    
    def calculate_performance_metrics(self, df: pd.DataFrame, risk_free_rate: float = 0.05) -> Dict:
        """Hitung performance metrics"""
        if 'Daily_Return' not in df.columns:
            df = self.calculate_returns(df)
        
        returns = df['Daily_Return'].dropna()
        
        if len(returns) == 0:
            return {}
        
        # Basic metrics
        total_return = df['Cumulative_Return'].iloc[-1] * 100 if 'Cumulative_Return' in df.columns else 0
        avg_return = returns.mean()
        std_return = returns.std()
        
        # Sharpe Ratio (annualized)
        daily_rf = risk_free_rate / 252
        excess_return = avg_return - daily_rf
        sharpe_ratio = excess_return / std_return * np.sqrt(252) if std_return != 0 else 0
        
        # Maximum Drawdown
        cumulative = (1 + returns/100).cumprod()
        running_max = cumulative.expanding().max()
        drawdown = (cumulative - running_max) / running_max
        max_drawdown = drawdown.min() * 100
        
        # Win rate
        win_rate = (returns > 0).sum() / len(returns) * 100
        
        # VaR (95%)
        var_95 = np.percentile(returns, 5)
        
        metrics = {
            'total_return_%': round(total_return, 2),
            'avg_daily_return_%': round(avg_return, 4),
            'daily_volatility_%': round(std_return, 4),
            'sharpe_ratio': round(sharpe_ratio, 3),
            'max_drawdown_%': round(max_drawdown, 2),
            'win_rate_%': round(win_rate, 2),
            'var_95_%': round(var_95, 4),
            'total_days': len(df),
            'positive_days': (returns > 0).sum(),
            'negative_days': (returns < 0).sum(),
        }
        
        return metrics
    
    def analyze_stock(self, df: pd.DataFrame, ticker: str) -> pd.DataFrame:
        """Analisis komprehensif satu saham"""
        print(f"  🔍 Analyzing {ticker}...")
        
        # Handle MultiIndex columns from yfinance
        if isinstance(df.columns, pd.MultiIndex):
            # Flatten: take first level (OHLCV names)
            df.columns = df.columns.get_level_values(0)
        
        # Standardize column names to title case
        df.columns = [col.strip().title() for col in df.columns]
        
        # 1. Calculate returns
        df = self.calculate_returns(df)
        
        # 2. Calculate moving averages
        df = self.calculate_moving_averages(df)
        
        # 3. Calculate RSI
        df = self.calculate_rsi(df)
        
        # 4. Calculate MACD
        df = self.calculate_macd(df)
        
        # 5. Calculate Bollinger Bands
        df = self.calculate_bollinger_bands(df)
        
        # 6. Calculate volatility
        df = self.calculate_volatility(df)
        
        # 7. Calculate performance metrics
        metrics = self.calculate_performance_metrics(df)
        
        # Store metrics as attributes
        df.attrs['ticker'] = ticker
        df.attrs['metrics'] = metrics
        
        print(f"    ✅ Analysis complete")
        
        return df
    
    def compare_stocks(self, stock_data: Dict[str, pd.DataFrame]) -> pd.DataFrame:
        """Bandingkan beberapa saham"""
        comparison_data = []
        
        for ticker, df in stock_data.items():
            metrics = df.attrs.get('metrics', {})
            
            if metrics:
                metrics['ticker'] = ticker
                # Add current price
                if 'Close' in df.columns and len(df) > 0:
                    metrics['current_price'] = df['Close'].iloc[-1]
                    metrics['price_change_%'] = ((df['Close'].iloc[-1] - df['Close'].iloc[0]) / df['Close'].iloc[0]) * 100
                
                comparison_data.append(metrics)
        
        if comparison_data:
            return pd.DataFrame(comparison_data)
        
        return pd.DataFrame()
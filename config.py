"""
Configuration for Stock Analysis Project
"""
import os
from datetime import datetime, timedelta

# ===== STOCK CONFIGURATION =====
TICKERS = [
    "BBCA.JK",    # Bank Central Asia
    "TLKM.JK",    # Telkom Indonesia  
    "BBRI.JK",    # Bank Rakyat Indonesia
    "ASII.JK",    # Astra International
    "UNVR.JK",    # Unilever Indonesia
]

# Analysis period (last 1 year by default)
END_DATE = datetime.now().strftime("%Y-%m-%d")
START_DATE = (datetime.now() - timedelta(days=365)).strftime("%Y-%m-%d")

# Data interval
INTERVAL = "1d"  # 1d, 1wk, 1mo

# ===== TECHNICAL INDICATORS =====
TECHNICAL_CONFIG = {
    'moving_averages': [5, 10, 20, 50, 200],
    'rsi_period': 14,
    'macd_fast': 12,
    'macd_slow': 26,
    'macd_signal': 9,
    'bollinger_period': 20,
    'bollinger_std': 2,
    'atr_period': 14,
}

# ===== VISUALIZATION =====
PLOT_CONFIG = {
    'figsize': (15, 10),
    'dpi': 100,
    'style': 'seaborn-v0_8-darkgrid',
    'color_palette': ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd'],
}

# ===== PATHS =====
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PATHS = {
    'data_raw': os.path.join(BASE_DIR, 'data', 'raw'),
    'data_processed': os.path.join(BASE_DIR, 'data', 'processed'),
    'data_results': os.path.join(BASE_DIR, 'data', 'results'),
    'reports': os.path.join(BASE_DIR, 'reports'),
    'notebooks': os.path.join(BASE_DIR, 'notebooks'),
}

# Create directories if they don't exist
for path in PATHS.values():
    os.makedirs(path, exist_ok=True)

# ===== ANALYSIS PARAMETERS =====
ANALYSIS_CONFIG = {
    'risk_free_rate': 0.05,  # 5% annual
    'trading_days_per_year': 252,
    'confidence_level': 0.95,  # For VaR calculation
}
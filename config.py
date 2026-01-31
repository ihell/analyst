import os
from datetime import datetime, timedelta

# ===== STOCK CONFIGURATION =====
# Gunakan ticker US dulu untuk testing
TICKERS = [
    "AAPL",      # Apple
    "MSFT",      # Microsoft
    "GOOGL",     # Google
    "AMZN",      # Amazon
    "TSLA",      # Tesla
]

# Untuk saham Indonesia, coba format lain:
INDONESIAN_TICKERS = [
    "BBCA.JK",
    "TLKM.JK", 
    "BBRI.JK",
    "ASII.JK",
    "UNVR.JK"
]

# Gunakan PERIOD bukan start/end (lebih reliable)
PERIOD = "6mo"  # 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max

# Atau jika mau pakai date range, pastikan di masa lalu
END_DATE = "2024-12-31"  # Pastikan tanggal sudah lewat
START_DATE = "2024-01-01"

# Data interval
INTERVAL = "1d"  # 1d, 1wk, 1mo

# ===== TECHNICAL INDICATORS =====
TECHNICAL_CONFIG = {
    'moving_averages': [5, 10, 20, 50],
    'rsi_period': 14,
    'macd_fast': 12,
    'macd_slow': 26,
    'macd_signal': 9,
}

# ===== VISUALIZATION =====
PLOT_CONFIG = {
    'figsize': (12, 8),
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

print(f"✅ Config loaded: Using {PERIOD} period")
print(f"📊 Tickers: {', '.join(TICKERS)}")
"""
Constants for the project
"""

# Market indices
INDICES = {
    'JKSE': '^JKSE',      # Jakarta Composite Index
    'LQ45': '^JKLQ45',    # LQ45 Index
    'SPX': '^GSPC',       # S&P 500
    'DJI': '^DJI',        # Dow Jones
}

# Sector codes
SECTORS = {
    'Financials': ['BBCA.JK', 'BBRI.JK', 'BMRI.JK'],
    'Telecom': ['TLKM.JK', 'EXCL.JK'],
    'Consumer': ['UNVR.JK', 'ICBP.JK'],
    'Infrastructure': ['ASII.JK', 'WIKA.JK'],
}

# Trading days per year
TRADING_DAYS = {
    'daily': 252,
    'weekly': 52,
    'monthly': 12,
}

# Risk-free rate (annual)
RISK_FREE_RATE = 0.05  # 5%
"""
Helper functions
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def format_currency(value):
    """Format nilai sebagai currency"""
    try:
        return f"Rp {value:,.0f}"
    except:
        return str(value)

def format_percentage(value):
    """Format nilai sebagai persentase"""
    try:
        return f"{value:.2f}%"
    except:
        return str(value)

def validate_date(date_str):
    """Validate date string"""
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def calculate_date_range(days_back=365):
    """Calculate date range from today"""
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days_back)
    
    return start_date.strftime('%Y-%m-%d'), end_date.strftime('%Y-%m-%d')

def create_directory(path):
    """Create directory if doesn't exist"""
    os.makedirs(path, exist_ok=True)
    return path

def get_file_size(filepath):
    """Get file size in MB"""
    try:
        size_bytes = os.path.getsize(filepath)
        return size_bytes / (1024 * 1024)  # Convert to MB
    except:
        return 0
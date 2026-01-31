"""
Setup script for the stock analysis project
"""
import os
import subprocess
import sys

def run_command(command):
    """Run a shell command"""
    print(f"➡️ Running: {command}")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"⚠️ Command failed: {result.stderr}")
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error running command: {e}")
        return False

def create_project_structure():
    """Create project structure"""
    print("\n📁 Creating project structure...")
    
    directories = [
        'src',
        'data/raw',
        'data/processed',
        'data/results',
        'notebooks',
        'utils',
        'tests',
        'reports'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"  ✅ Created: {directory}/")
    
    # Create __init__.py files
    init_files = ['src/__init__.py', 'utils/__init__.py', 'tests/__init__.py']
    
    for init_file in init_files:
        with open(init_file, 'w') as f:
            f.write('"""Package initialization"""\n')
        print(f"  ✅ Created: {init_file}")
    
    return True

def check_python():
    """Check Python installation"""
    print("\n🐍 Checking Python installation...")
    
    try:
        result = subprocess.run([sys.executable, '--version'], capture_output=True, text=True)
        print(f"  ✅ Python: {result.stdout.strip()}")
        return True
    except Exception as e:
        print(f"❌ Python not found: {e}")
        return False

def install_requirements():
    """Install required packages"""
    print("\n📦 Installing requirements...")
    
    # Create requirements.txt if it doesn't exist
    if not os.path.exists('requirements.txt'):
        requirements = """pandas>=2.0.0
numpy>=1.24.0
matplotlib>=3.7.0
seaborn>=0.12.0
yfinance>=0.2.0
mplfinance>=0.12.0
ta>=0.10.0
jupyter>=1.0.0
python-dotenv>=1.0.0
"""
        with open('requirements.txt', 'w') as f:
            f.write(requirements)
        print("  ✅ Created: requirements.txt")
    
    # Install packages
    return run_command(f"{sys.executable} -m pip install -r requirements.txt")

def create_config_file():
    """Create config.py file"""
    print("\n⚙️ Creating config.py...")
    
    config_content = '''"""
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
'''
    
    with open('config.py', 'w') as f:
        f.write(config_content)
    
    print("  ✅ Created: config.py")
    return True

def create_main_file():
    """Create main.py file"""
    print("\n📝 Creating main.py...")
    
    # This would be a simplified version
    main_content = '''#!/usr/bin/env python3
"""
Main script untuk analisis saham
"""
import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def main():
    print("="*60)
    print("🚀 STOCK ANALYSIS PROJECT")
    print("="*60)
    print("\\nRun the setup first: python setup.py")
    print("Then create the source files in src/")

if __name__ == "__main__":
    main()
'''
    
    with open('main.py', 'w') as f:
        f.write(main_content)
    
    print("  ✅ Created: main.py")
    return True

def main():
    """Main setup function"""
    print("="*60)
    print("SETUP SCRIPT FOR STOCK ANALYSIS PROJECT")
    print("="*60)
    
    # Check Python
    if not check_python():
        print("\n❌ Python not found. Please install Python 3.8+ first.")
        return
    
    # Create structure
    create_project_structure()
    
    # Create config file
    create_config_file()
    
    # Create main file
    create_main_file()
    
    # Install requirements
    if install_requirements():
        print("\n✅ Requirements installed successfully!")
    else:
        print("\n⚠️ Some requirements may not have installed properly")
    
    print("\n" + "="*60)
    print("SETUP COMPLETE!")
    print("="*60)
    print("\n📋 Next steps:")
    print("1. Create the source files in src/ folder")
    print("2. Run: python main.py")
    print("3. Or run: jupyter notebook")
    print("\n📁 Project structure created:")
    print("  • src/ - Source code")
    print("  • data/ - Data files")
    print("  • notebooks/ - Jupyter notebooks")
    print("  • utils/ - Utility functions")
    print("  • reports/ - Analysis reports")

if __name__ == "__main__":
    main()
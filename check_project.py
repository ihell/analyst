"""
Script untuk mengecek setup project
"""
import sys
import os

def check_project_structure():
    """Cek struktur project"""
    print("🔍 CHECKING PROJECT STRUCTURE")
    print("="*50)
    
    required_dirs = [
        'src',
        'data/raw',
        'data/processed', 
        'data/results',
        'notebooks',
        'utils',
        'tests',
        'reports'
    ]
    
    required_files = [
        'main.py',
        'config.py',
        'requirements.txt',
        'src/__init__.py',
        'src/data_fetcher.py',
        'src/data_analyzer.py',
        'src/visualizer.py',
        'utils/__init__.py',
        'utils/helpers.py',
        'utils/constants.py'
    ]
    
    all_good = True
    
    # Check directories
    print("\n📁 Checking directories:")
    for dir_path in required_dirs:
        if os.path.exists(dir_path):
            print(f"  ✅ {dir_path}/")
        else:
            print(f"  ❌ {dir_path}/ (missing)")
            all_good = False
    
    # Check files
    print("\n📄 Checking files:")
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"  ✅ {file_path}")
        else:
            print(f"  ❌ {file_path} (missing)")
            all_good = False
    
    return all_good

def check_python_environment():
    """Cek Python environment"""
    print("\n🐍 Checking Python environment:")
    
    try:
        import pandas as pd
        print(f"  ✅ pandas: {pd.__version__}")
    except ImportError:
        print("  ❌ pandas: NOT INSTALLED")
        return False
    
    try:
        import numpy as np
        print(f"  ✅ numpy: {np.__version__}")
    except ImportError:
        print("  ❌ numpy: NOT INSTALLED")
        return False
    
    try:
        import matplotlib.pyplot as plt
        print(f"  ✅ matplotlib: Installed")
    except ImportError:
        print("  ❌ matplotlib: NOT INSTALLED")
        return False
    
    try:
        import yfinance as yf
        print(f"  ✅ yfinance: Installed")
    except ImportError:
        print("  ❌ yfinance: NOT INSTALLED")
        return False
    
    return True

def test_data_fetching():
    """Test data fetching"""
    print("\n📥 Testing data fetching:")
    
    try:
        import yfinance as yf
        data = yf.download("BBCA.JK", period="1d", progress=False)
        
        if not data.empty:
            print(f"  ✅ Successfully fetched data for BBCA.JK")
            print(f"     Rows: {len(data)}, Columns: {list(data.columns)}")
            return True
        else:
            print("  ❌ No data returned")
            return False
            
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return False

def main():
    """Main check function"""
    print("="*50)
    print("PROJECT SETUP VERIFICATION")
    print("="*50)
    
    # Check virtual environment
    print("\n🌿 Checking virtual environment:")
    if 'venv' in sys.prefix or 'VIRTUAL_ENV' in os.environ:
        print("  ✅ Virtual environment active")
    else:
        print("  ⚠️ Virtual environment not active")
        print("    Run: source venv/bin/activate")
    
    # Run checks
    structure_ok = check_project_structure()
    env_ok = check_python_environment()
    fetch_ok = test_data_fetching()
    
    print("\n" + "="*50)
    print("VERIFICATION RESULTS")
    print("="*50)
    
    if structure_ok and env_ok and fetch_ok:
        print("\n🎉 ALL CHECKS PASSED!")
        print("\n🚀 You can now run the project:")
        print("   python main.py")
    else:
        print("\n⚠️ SOME CHECKS FAILED")
        print("\n🔧 Fix the issues above before running the project")
    
    print("\n📋 Quick start:")
    print("   1. Ensure virtual environment is active")
    print("   2. Install requirements: pip install -r requirements.txt")
    print("   3. Run: python main.py")
    print("   4. Check results in reports/ folder")

if __name__ == "__main__":
    main()
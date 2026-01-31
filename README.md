# 📈 Stock Data Analysis Project

Aplikasi Python untuk analisis data saham real-time dengan technical indicators, visualisasi, dan laporan komprehensif.

## 🎯 Fitur Utama

- **📥 Data Fetching** - Unduh data saham dari Yahoo Finance
- **📊 Technical Analysis** - RSI, MACD, Bollinger Bands, Moving Averages
- **📈 Performance Metrics** - Return, Volatility, Sharpe Ratio, Max Drawdown
- **🎨 Visualization** - Grafik interactive dan dashboard
- **📋 Report Generation** - Export ke CSV dan Text Report
- **⚡ Multi-Stock Analysis** - Analisis dan perbandingan multiple saham

## 📋 Prerequisites

- Python 3.8+
- pip atau conda
- Virtual environment (recommended)

## 🚀 Instalasi & Setup

### 1. Clone Repository
```bash
git clone <repo-url>
cd analyst
```

### 2. Buat Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# atau
venv\Scripts\activate  # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## 🏃 Cara Menjalankan

### Quick Start
```bash
python main.py
```

### Dengan Konfigurasi Custom

Edit `config.py` untuk mengubah:
- **TICKERS** - Daftar saham yang dianalisis
- **START_DATE & END_DATE** - Periode analisis
- **PERIOD** - 6mo, 1y, 2y, dst

Contoh:
```python
TICKERS = ["AAPL", "MSFT", "GOOGL", "TSLA"]
START_DATE = "2024-01-01"
END_DATE = "2024-12-31"
```

Kemudian jalankan:
```bash
python main.py
```

## 📁 Struktur Project

```
analyst/
├── main.py                 # Main script
├── config.py              # Konfigurasi project
├── requirements.txt       # Dependencies
├── README.md             # Documentation
│
├── src/                  # Source code
│   ├── __init__.py
│   ├── data_fetcher.py   # Download data saham
│   ├── data_analyzer.py  # Analisis teknikal
│   ├── visualizer.py     # Visualisasi grafik
│   └── report_generator.py # Generate report
│
├── data/
│   ├── raw/              # Data mentah dari API
│   ├── processed/        # Data yang sudah dianalisis
│   └── results/          # Hasil analisis
│
├── reports/              # Output files
│   ├── *.png            # Grafik dan dashboard
│   ├── *.csv            # Report CSV
│   └── *.txt            # Report text
│
├── notebooks/            # Jupyter notebooks
│   └── 01_data_exploration.ipynb
│
└── tests/                # Unit tests
```

## 📊 Output Files

### Data Files
- `data/raw/` - CSV file data mentah setiap saham
- `data/processed/` - CSV file data teranalisis dengan indicators

### Visualizations
- `dashboard.png` - Perbandingan harga semua saham
- `{TICKER}_technical.png` - Analisis teknikal per saham

### Reports
- `stock_analysis_report_*.txt` - Laporan detail text
- `stock_analysis_*.csv` - Tabel perbandingan CSV

## 🔧 Technical Indicators

| Indicator | Parameter | Deskripsi |
|-----------|-----------|-----------|
| **SMA** | 5, 10, 20, 50, 200 | Simple Moving Average |
| **EMA** | 5, 10, 20, 50, 200 | Exponential Moving Average |
| **RSI** | 14 | Relative Strength Index |
| **MACD** | 12, 26, 9 | Moving Average Convergence Divergence |
| **Bollinger Bands** | 20, 2 | Volatility bands |
| **ATR** | 14 | Average True Range |

## 📈 Performance Metrics

- **Total Return (%)** - Persentase keuntungan total
- **Daily Return (%)** - Rata-rata return harian
- **Volatility (%)** - Standar deviasi return harian
- **Sharpe Ratio** - Risk-adjusted return
- **Max Drawdown (%)** - Penurunan maksimal dari peak
- **Win Rate (%)** - Persentase hari profitable
- **VaR (95%)** - Value at Risk

## 💻 Contoh Usage

### Analisis Single Stock
```python
from src.data_fetcher import StockDataFetcher
from src.data_analyzer import StockAnalyzer

fetcher = StockDataFetcher()
data = fetcher.fetch_stock_data("AAPL", "2024-01-01", "2024-12-31")

analyzer = StockAnalyzer()
analyzed = analyzer.analyze_stock(data, "AAPL")

print(analyzed.attrs['metrics'])
```

### Analisis Multiple Stocks
```bash
python main.py
```

## 🧪 Testing

```bash
python -m pytest tests/
```

## 📦 Dependencies

- pandas - Data manipulation
- yfinance - Yahoo Finance API
- numpy - Numerical computing
- matplotlib - Visualization
- seaborn - Statistical visualization

Lihat `requirements.txt` untuk versi lengkap.

## 🤝 Contributing

1. Fork repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push ke branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📄 License

MIT License - see LICENSE file

## 👤 Author

Data Analyst Team

## 📞 Support

Untuk pertanyaan atau issue, buat issue di GitHub atau hubungi tim developer.

---

**Last Updated:** January 31, 2026

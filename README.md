# Stock Data Framework

A Python-based framework for fetching and storing historical stock data from Indian stock exchanges (NSE and BSE).

## Overview

This framework automatically downloads 2 years of historical stock data using Yahoo Finance API and stores it locally for analysis.

## Features

- 📊 Fetches historical stock data for the last 2 years
- 🔄 Automatically tries both NSE (.NS) and BSE (.BO) exchanges
- 💾 Stores data as CSV files for easy access
- 📝 Supports batch processing from a stock list
- ⚠️ Error handling and progress tracking

## Project Structure

```
Stock/
├── README.md               # This file
├── stocks_list.txt         # List of stock symbols to fetch
├── services/
│   └── get_data.py        # Main script to fetch stock data
└── raw_data/              # Output folder for CSV files
```

## Setup

### Prerequisites

- Python 3.7+
- Required packages: `yfinance`, `pandas`

### Installation

1. Clone or download this repository
2. Install dependencies:
   ```powershell
   pip install yfinance pandas
   ```

## Usage

### 1. Configure Stock List

Add stock symbols (one per line) to `stocks_list.txt`:
```
NIITLTD
RADHIKAJWE
ONGC
HCLTECH
...
```

### 2. Run the Data Fetcher

Execute the script from the project root:
```powershell
python services\get_data.py
```

The script will:
- Read all stock symbols from `stocks_list.txt`
- Try to fetch data from NSE first, then BSE if not available
- Save each stock's data as `{SYMBOL}.csv` in the `raw_data/` folder
- Display progress and a summary report

### 3. Access the Data

Downloaded CSV files will be available in the `raw_data/` folder with columns:
- Date (index)
- Open
- High
- Low
- Close
- Volume
- Dividends
- Stock Splits

## Configuration

You can modify the data fetch period by changing the `stock_data_period` variable in `services/get_data.py`:
```python
stock_data_period = '2y'  # Options: '1d', '5d', '1mo', '3mo', '6mo', '1y', '2y', '5y', '10y', 'ytd', 'max'
```

## Output

- Successfully fetched stocks → CSV files in `raw_data/`
- Summary report showing success/failure counts
- Detailed logs for each stock processed

## Notes

- The framework automatically handles both NSE and BSE exchanges
- If a stock is not found on either exchange, it will be skipped
- Existing CSV files will be overwritten on re-run

## License

This project is for educational and personal use.

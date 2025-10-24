import yfinance as yf
import pandas as pd
import os
from datetime import datetime, timedelta
from pathlib import Path

stock_data_period = '2y'

def read_stock_list(file_path):
    """Read stock symbols from the stocks_list.txt file."""
    with open(file_path, 'r') as f:
        stocks = [line.strip() for line in f if line.strip()]
    return stocks


def fetch_stock_data(symbol, period=stock_data_period):
    """Fetch stock data for a given symbol using yfinance."""
    # Try NSE first, then BSE if NSE fails
    exchanges = ['.NS', '.BO']
    
    for exchange in exchanges:
        try:
            ticker_symbol = f"{symbol}{exchange}"
            exchange_name = "NSE" if exchange == '.NS' else "BSE"
            print(f"Fetching data for {ticker_symbol} ({exchange_name})...")
            
            # Download stock data
            stock = yf.Ticker(ticker_symbol)
            df = stock.history(period=period)
            
            if df.empty:
                print(f"Warning: No data found for {ticker_symbol} on {exchange_name}")
                continue  # Try next exchange
            
            print(f"Successfully fetched {len(df)} records for {ticker_symbol} from {exchange_name}")
            return df
        
        except Exception as e:
            print(f"Error fetching data for {ticker_symbol}: {str(e)}")
            continue  # Try next exchange
    
    # If we reach here, both exchanges failed
    print(f"Failed to fetch data for {symbol} from both NSE and BSE\n")
    return None


def save_stock_data(df, symbol, output_dir):
    """Save stock data to CSV file in the raw_data folder."""
    if df is not None and not df.empty:
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        # Save to CSV
        output_file = os.path.join(output_dir, f"{symbol}.csv")
        df.to_csv(output_file)
        print(f"Data saved to {output_file}\n")
        return True
    return False


def main():
    """Main function to fetch and store stock data."""
    # Get the project root directory
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    
    # Define paths
    stocks_list_file = project_root / "stocks_list.txt"
    raw_data_dir = project_root / "raw_data"
    
    print("=" * 60)
    print("Stock Data Fetcher - Last 2 Years")
    print("=" * 60)
    print(f"Reading stock list from: {stocks_list_file}")
    print(f"Output directory: {raw_data_dir}")
    print("=" * 60 + "\n")
    
    # Read stock symbols
    stocks = read_stock_list(stocks_list_file)
    print(f"Found {len(stocks)} stocks to fetch\n")
    
    # Fetch and save data for each stock
    success_count = 0
    failed_count = 0
    
    for i, symbol in enumerate(stocks, 1):
        print(f"[{i}/{len(stocks)}] Processing {symbol}...")
        df = fetch_stock_data(symbol, period='2y')
        
        if save_stock_data(df, symbol, raw_data_dir):
            success_count += 1
        else:
            failed_count += 1
    
    # Summary
    print("=" * 60)
    print("Summary:")
    print(f"Total stocks processed: {len(stocks)}")
    print(f"Successfully fetched: {success_count}")
    print(f"Failed: {failed_count}")
    print("=" * 60)


if __name__ == "__main__":
    main()

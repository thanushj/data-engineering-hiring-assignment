"""
Data Engineering Intern Hiring Assignment

This script:
1. Aggregates daily stock data into monthly OHLC format
2. Calculates SMA 10, SMA 20, EMA 10, EMA 20 using monthly close prices
3. Writes one CSV file per ticker (24 rows each)

Author: Thanush J
"""
import pandas as pd


def load_data(file_path: str) -> pd.DataFrame:

    df = pd.read_csv(file_path)  # Load raw input data from CSV
    
    df["date"] = pd.to_datetime(df["date"])  # Convert date column to datetime to enable time-based operations
    
    df = df.sort_values(["ticker", "date"])   # Sort by ticker and date to ensure deterministic processing
    
    df.set_index("date", inplace=True)   # Set date as index for efficient resampling
    
    return df


def aggregate_monthly(df: pd.DataFrame) -> pd.DataFrame:
    # Aggregate daily stock data into monthly OHLC format per ticker
    monthly = (
        df.groupby("ticker")
          .resample("ME")  # Month-end frequency for consistent financial reporting
          .agg({
              "open": "first",    # First available price of the month
              "high": "max",      # Highest traded price within the month
              "low": "min",       # Lowest traded price within the month
              "close": "last",    # Last available price of the month
              "volume": "sum"     # Total traded volume for the month
          })
          .reset_index()
    )

    return monthly


def calculate_indicators(monthly: pd.DataFrame) -> pd.DataFrame:
    # Calculate 10-period Simple Moving Average on monthly close prices
    monthly["SMA_10"] = (
        monthly.groupby("ticker")["close"]
               .transform(lambda x: x.rolling(10).mean())
    )

    # Calculate 20-period Simple Moving Average on monthly close prices
    monthly["SMA_20"] = (
        monthly.groupby("ticker")["close"]
               .transform(lambda x: x.rolling(20).mean())
    )

    # Calculate 10-period Exponential Moving Average (higher weight to recent data)
    monthly["EMA_10"] = (
        monthly.groupby("ticker")["close"]
               .transform(lambda x: x.ewm(span=10, adjust=False).mean())
    )

    # Calculate 20-period Exponential Moving Average
    monthly["EMA_20"] = (
        monthly.groupby("ticker")["close"]
               .transform(lambda x: x.ewm(span=20, adjust=False).mean())
    )

    return monthly


def write_output_files(df: pd.DataFrame) -> None:
    # Write one output CSV per ticker to keep outputs isolated and easy to validate
    for ticker, data in df.groupby("ticker"):
        output = data[
            ["date", "open", "high", "low", "close",
             "SMA_10", "SMA_20", "EMA_10", "EMA_20"]
        ]

        output.to_csv(f"result_{ticker}.csv", index=False)


def main() -> None:

    df = load_data("output_file.csv")     # Load and prepare raw input data

    monthly = aggregate_monthly(df)    # Convert daily data into monthly aggregates
    
    final_df = calculate_indicators(monthly)      # Compute technical indicators on monthly close prices

    write_output_files(final_df)     # Persist results as individual CSV files per ticker
   
    print("Processing completed successfully.")


if __name__ == "__main__":
    main()

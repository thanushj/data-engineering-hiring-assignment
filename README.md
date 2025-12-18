# Data Engineering Intern Hiring Assignment

## Overview
This project demonstrates a clean and reliable approach to transforming high-frequency financial data into a monthly analytical view. The goal is to make daily stock data easier to reason about at scale while preserving accuracy, traceability, and financial correctness.

The solution is implemented entirely in Python using Pandas, with a strong focus on readability, correctness, and modular design.

---

## Problem Statement
The task is to process two years of daily stock price data for multiple tickers and produce monthly summaries that can be directly used by analysts or downstream systems.

Specifically, the solution:
- Resamples daily stock data into a monthly frequency
- Computes monthly OHLC (Open, High, Low, Close) values
- Calculates SMA 10, SMA 20, EMA 10, and EMA 20 using monthly closing prices
- Generates one output CSV file per stock ticker for easy validation and consumption

---

## Approach
The solution follows a step-by-step, deterministic data transformation flow:

- Daily data is sorted and indexed to ensure time-series correctness
- Monthly aggregation uses month-end boundaries to align with standard financial reporting
- Open and Close prices are treated as point-in-time values (first and last trading day), not averages
- Technical indicators are computed using Pandas’ native rolling and exponential window functions
- The code is organized into small, well-scoped functions to separate transformation logic from file I/O

This structure keeps the pipeline easy to review, test, and extend.

---

## Assumptions
- The input dataset contains complete and continuous daily records per ticker
- The data spans exactly two full years, resulting in 24 monthly records per stock
- Month-end resampling (`ME`) is the expected aggregation boundary for financial analysis

---

## How to Run
```bash
pip install pandas
python solution.py

# fx-return-toolkit

A tiny Python tool for turning a price series into simple returns and log returns.

## What it does

- reads a CSV file with `date` and `price`
- calculates simple return and log return
- writes a new CSV file for quick inspection

## Example

```bash
python fx_returns.py example_prices.csv output_returns.csv
```

## Input format

```csv
date,price
2026-01-01,7.10
2026-01-02,7.12
```

## Output columns

- `date`
- `price`
- `simple_return`
- `log_return`

## Notes

This repository is intentionally minimal and is suitable for small teaching or research demos.

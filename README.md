# E-Commerce Sales & Customer Insights Analysis

**Portfolio project | Python · Pandas · SQL · Matplotlib**

## Business objective
Explore transaction data to understand revenue drivers, product-category performance, geographic patterns, and customer value. Translate findings into practical marketing and inventory recommendations.

## Dataset
`data/ecommerce_transactions.csv` contains **50,000 synthetically generated transaction records** across 2024. It includes order date, customer ID, category, quantity, unit price, discount, revenue, and city. It is simulated portfolio data, not real company data.

## Analysis included
- Data validation and duplicate removal
- Monthly revenue trend analysis
- Product-category and city performance
- Discount and average-order-value exploration
- RFM customer segmentation (recency, frequency, monetary value)
- SQL queries for common business questions

## Run locally
```bash
pip install -r requirements.txt
python analysis.py
```
Outputs are written to `outputs/`.

## Suggested business interpretation
Use the generated category, city, and RFM tables to identify high-performing segments, customers needing retention campaigns, and categories that may need inventory or promotional review. Do not claim a measured uplift unless you run an experiment; recommendations are hypotheses based on the simulated data.

## Important note
All data is synthetic and all results are illustrative. This project is intended as a learning/portfolio example only.

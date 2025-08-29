# Card Data Analysis

This project implements SQL queries for analyzing credit, debit, and prepaid card data, including domestic and cross-border transactions.

## Project Structure

```
Cards/
├── csv/                          # Original Excel files (schema)
│   ├── cards.xlsx
│   ├── merchants.xlsx
│   └── transactions.xlsx
├── cards-analysis/               # uv virtual environment
├── generate_sample_data.py       # Script to generate sample data
├── sql_queries.py               # SQL queries implementation
├── requirements.txt             # Project dependencies
├── README.md                    # This file
└── Results:
    ├── cards_data.csv
    ├── merchants_data.csv
    ├── transactions_data.csv
    ├── query1_domestic_vs_crossborder.csv
    ├── query2_merchants_with_4plus_clients.csv
    └── query3_spend_share_by_industry.csv
```

## Environment Setup

### 1. Create and activate virtual environment with uv

```bash
# Create virtual environment
uv venv cards-analysis

# Activate virtual environment
source cards-analysis/bin/activate

# Install dependencies
uv pip install pandas openpyxl
```

### 2. Run analysis

```bash
# Generate sample data
python3 generate_sample_data.py

# Execute SQL queries
python3 sql_queries.py
```

## Implemented Queries

### 1. Domestic vs Cross-Border Transactions per Card

Shows for each card the total number of domestic transactions (same country for issuer and merchant) and cross-border transactions (different countries).

**Expected result:**
```
num_card  dom_txns  xb_txns
       1         4        1
       2         5        0
       3         6        3
```

### 2. Merchants with More than 4 Clients

Lists merchants that have more than 4 unique clients.

**Expected result:**
```
id_merch  num_clients
      10            6
      20            6
      40            5
```

### 3. Spend Share per Card by Industry

Shows the percentage share of each card in the total spending of each industry.

**Expected result:**
```
num_card  industry  spend_share
       0      FOOD        14.49
       0    TRAVEL         2.91
       1    TRAVEL        20.73
       1      FOOD        15.94
```

## Table Schema

### Cards
- `num_card` (int): Card number (primary key)
- `type` (string): Card type (CR=Credit, DB=Debit, PP=Prepaid)
- `iss_country` (string): Card issuer country

### Merchants
- `id_merch` (int): Merchant ID (primary key)
- `industry` (varchar): Merchant industry
- `merch_country` (varchar): Merchant country

### Transactions
- `id_transaction` (int): Transaction ID (primary key)
- `txn_date` (date): Transaction date
- `num_card` (int): Card number (foreign key)
- `id_merch` (int): Merchant ID (foreign key)
- `amt` (double): Transaction amount

## Assumptions

- 1 person can have only 1 card
- Each merchant has only one industry
- Domestic spend: `iss_country = merch_country`
- Cross-border spend: `iss_country ≠ merch_country`
- Spend share: `(card_industry_spend / total_industry_spend) * 100`

## Technologies Used

- **Python 3.11+**
- **uv**: Virtual environment and dependency manager
- **pandas**: Data manipulation and analysis
- **openpyxl**: Excel file reading
- **numpy**: Numerical operations

## How to Deactivate Environment

```bash
deactivate
```

## Notes

- The original Excel files contain only the table schema
- Sample data is randomly generated for demonstration
- SQL queries are implemented using pandas to simulate database operations
- All results are saved to CSV files for further analysis
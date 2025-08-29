import pandas as pd
import numpy as np

# Load the generated data
cards_df = pd.read_csv('cards_data.csv')
merchants_df = pd.read_csv('merchants_data.csv')
transactions_df = pd.read_csv('transactions_data.csv')

print("=" * 80)
print("CARD DATA ANALYSIS - SQL QUERIES")
print("=" * 80)

# Query 1: For each card the total number of domestic transactions and cross-border transactions
print("\n1. DOMESTIC VS CROSS-BORDER TRANSACTIONS PER CARD")
print("-" * 60)

# Join transactions with cards and merchants to get country information
txn_with_countries = transactions_df.merge(cards_df, on='num_card') \
                                   .merge(merchants_df, on='id_merch')

# Classify transactions as domestic or cross-border
txn_with_countries['is_domestic'] = txn_with_countries['iss_country'] == txn_with_countries['merch_country']

# Count domestic and cross-border transactions per card
query1_result = txn_with_countries.groupby('num_card').agg({
    'is_domestic': [lambda x: sum(x), lambda x: sum(~x)]
}).round(0).astype(int)

query1_result.columns = ['dom_txns', 'xb_txns']
query1_result = query1_result.reset_index()

print("num_card  dom_txns  xb_txns")
for _, row in query1_result.head(10).iterrows():
    print(f"{row['num_card']:8d}  {row['dom_txns']:8d}  {row['xb_txns']:7d}")

# Query 2: The number of clients of each merchant, if the merchant has more than 4 clients
print("\n\n2. MERCHANTS WITH MORE THAN 4 CLIENTS")
print("-" * 60)

# Count unique cards (clients) per merchant
clients_per_merchant = transactions_df.groupby('id_merch')['num_card'].nunique().reset_index()
clients_per_merchant.columns = ['id_merch', 'num_clients']

# Filter merchants with more than 4 clients
query2_result = clients_per_merchant[clients_per_merchant['num_clients'] > 4]

print("id_merch  num_clients")
for _, row in query2_result.iterrows():
    print(f"{row['id_merch']:8d}  {row['num_clients']:11d}")

# Query 3: For each industry, show the share of spend per card
print("\n\n3. SPEND SHARE PER CARD BY INDUSTRY")
print("-" * 60)

# Join transactions with merchants to get industry information
txn_with_industry = transactions_df.merge(merchants_df, on='id_merch')

# Calculate total spend per card per industry
card_industry_spend = txn_with_industry.groupby(['num_card', 'industry'])['amt'].sum().reset_index()
card_industry_spend.columns = ['num_card', 'industry', 'total_spend']

# Calculate total spend per industry (across all cards)
industry_total_spend = txn_with_industry.groupby('industry')['amt'].sum().reset_index()
industry_total_spend.columns = ['industry', 'industry_spend']

# Calculate spend share
query3_result = card_industry_spend.merge(industry_total_spend, on='industry')
query3_result['spend_share'] = (query3_result['total_spend'] / query3_result['industry_spend']) * 100
query3_result = query3_result[['num_card', 'industry', 'spend_share']].sort_values(['num_card', 'industry'])

print("num_card  industry  spend_share")
for _, row in query3_result.head(15).iterrows():
    print(f"{row['num_card']:8d}  {row['industry']:8s}  {row['spend_share']:11.2f}")

print("\n" + "=" * 80)
print("EQUIVALENT SQL QUERIES:")
print("=" * 80)

print("\n-- Query 1: Domestic vs cross-border transactions per card")
print("""
WITH txn_classified AS (
    SELECT 
        t.num_card,
        CASE WHEN c.iss_country = m.merch_country THEN 1 ELSE 0 END AS is_domestic
    FROM transactions t
    JOIN cards c ON t.num_card = c.num_card
    JOIN merchants m ON t.id_merch = m.id_merch
)
SELECT 
    num_card,
    SUM(is_domestic) AS dom_txns,
    SUM(1 - is_domestic) AS xb_txns
FROM txn_classified
GROUP BY num_card
ORDER BY num_card;
""")

print("\n-- Query 2: Merchants with more than 4 clients")
print("""
SELECT 
    id_merch,
    COUNT(DISTINCT num_card) AS num_clients
FROM transactions
GROUP BY id_merch
HAVING COUNT(DISTINCT num_card) > 4
ORDER BY id_merch;
""")

print("\n-- Query 3: Spend share per card by industry")
print("""
WITH card_industry_spend AS (
    SELECT 
        t.num_card,
        m.industry,
        SUM(t.amt) AS total_spend
    FROM transactions t
    JOIN merchants m ON t.id_merch = m.id_merch
    GROUP BY t.num_card, m.industry
),
industry_total_spend AS (
    SELECT 
        m.industry,
        SUM(t.amt) AS industry_spend
    FROM transactions t
    JOIN merchants m ON t.id_merch = m.id_merch
    GROUP BY m.industry
)
SELECT 
    cis.num_card,
    cis.industry,
    (cis.total_spend / its.industry_spend) * 100 AS spend_share
FROM card_industry_spend cis
JOIN industry_total_spend its ON cis.industry = its.industry
ORDER BY cis.num_card, cis.industry;
""")

# Save results to CSV files
query1_result.to_csv('query1_domestic_vs_crossborder.csv', index=False)
query2_result.to_csv('query2_merchants_with_4plus_clients.csv', index=False)
query3_result.to_csv('query3_spend_share_by_industry.csv', index=False)

print("\n" + "=" * 80)
print("RESULTS SAVED TO:")
print("- query1_domestic_vs_crossborder.csv")
print("- query2_merchants_with_4plus_clients.csv")
print("- query3_spend_share_by_industry.csv")
print("=" * 80)
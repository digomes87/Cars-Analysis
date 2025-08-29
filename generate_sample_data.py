import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Generate Cards data
num_cards = 20
cards_data = {
    'num_card': range(1, num_cards + 1),
    'type': np.random.choice(['CR', 'DB', 'PP'], num_cards),
    'iss_country': np.random.choice(['BR', 'US', 'UK', 'FR', 'DE'], num_cards)
}
cards_df = pd.DataFrame(cards_data)

# Generate Merchants data
num_merchants = 15
merchants_data = {
    'id_merch': range(10, 10 + num_merchants * 10, 10),  # 10, 20, 30, ...
    'industry': np.random.choice(['FOOD', 'TRAVEL', 'TECH', 'RETAIL', 'HEALTH'], num_merchants),
    'merch_country': np.random.choice(['BR', 'US', 'UK', 'FR', 'DE'], num_merchants)
}
merchants_df = pd.DataFrame(merchants_data)

# Generate Transactions data
num_transactions = 200
start_date = datetime(2024, 1, 1)
end_date = datetime(2024, 12, 31)

transactions_data = {
    'id_transaction': range(1, num_transactions + 1),
    'txn_date': [start_date + timedelta(days=random.randint(0, (end_date - start_date).days)) 
                 for _ in range(num_transactions)],
    'num_card': np.random.choice(cards_df['num_card'], num_transactions),
    'id_merch': np.random.choice(merchants_df['id_merch'], num_transactions),
    'amt': np.round(np.random.uniform(10, 1000, num_transactions), 2)
}
transactions_df = pd.DataFrame(transactions_data)

# Save to CSV files
cards_df.to_csv('cards_data.csv', index=False)
merchants_df.to_csv('merchants_data.csv', index=False)
transactions_df.to_csv('transactions_data.csv', index=False)

print("Sample data generated successfully!")
print(f"Cards: {len(cards_df)} records")
print(f"Merchants: {len(merchants_df)} records")
print(f"Transactions: {len(transactions_df)} records")

# Display sample data
print("\n=== CARDS SAMPLE ===")
print(cards_df.head())
print("\n=== MERCHANTS SAMPLE ===")
print(merchants_df.head())
print("\n=== TRANSACTIONS SAMPLE ===")
print(transactions_df.head())
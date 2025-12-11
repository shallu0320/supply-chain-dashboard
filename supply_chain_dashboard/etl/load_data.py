"""
ETL script to load CSVs into a SQLite database and create simple views.
Run: python load_data.py
"""
import sqlite3
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parents[1]
db_path = root / 'supply_chain.db'
data_dir = root / 'data'
schema_file = root / 'sql' / 'schema.sql'

# Create DB and tables
conn = sqlite3.connect(db_path)
cur = conn.cursor()
schema_sql = open(schema_file, 'r', encoding="utf-8").read()
cur.executescript(schema_sql)
conn.commit()

# Load CSVs
df_inv = pd.read_csv(data_dir / 'inventory.csv')
df_sup = pd.read_csv(data_dir / 'suppliers.csv')
df_ord = pd.read_csv(data_dir / 'orders.csv')

df_inv.to_sql('inventory', conn, if_exists='append', index=False)
df_sup.to_sql('suppliers', conn, if_exists='append', index=False)
df_ord.to_sql('orders', conn, if_exists='append', index=False)

# Create views for Power BI consumption
cur.execute("""
CREATE VIEW IF NOT EXISTS vw_inventory_health AS
SELECT i.sku, i.sku_name, i.warehouse, i.on_hand, i.reorder_point,
       CASE WHEN i.on_hand <= i.reorder_point THEN 1 ELSE 0 END AS reorder_needed,
       i.lead_time_days, i.unit_cost
FROM inventory i;
""")

cur.execute("""
CREATE VIEW IF NOT EXISTS vw_supplier_performance AS
SELECT s.supplier_id, s.supplier_name, s.lead_time_mean_days, s.on_time_delivery_pct, s.defect_rate_pct,
       COUNT(o.order_id) AS orders_count
FROM suppliers s
LEFT JOIN orders o ON o.supplier_id = s.supplier_id
GROUP BY s.supplier_id;
""")

conn.commit()
conn.close()
print("Loaded data into", db_path)

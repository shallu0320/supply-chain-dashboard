Power BI Setup & Recommendations

1. Data Source:
   - Connect to `supply_chain.db` SQLite created by `etl/load_data.py`.
   - Or import CSVs in `data/`.

2. Data Model:
   - Use 'inventory', 'suppliers', 'orders' tables.
   - Create relationships: orders.sku -> inventory.sku ; orders.supplier_id -> suppliers.supplier_id

3. Recommended Tables/Views:
   - vw_inventory_health
   - vw_supplier_performance

4. Suggested visuals:
   - KPI cards: Inventory Turnover (calc), Days of Inventory on Hand, Stockout Probability
   - Line chart: demand over time (orders by order_date)
   - Matrix: Supplier scorecard
   - Table: Items needing reorder

5. Performance:
   - Use star schema where possible. Keep heavy queries in the database (views).

6. Import Tips:
   - Apply query folding where possible. Use incremental refresh for larger datasets.

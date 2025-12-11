# Supply Chain & Inventory Optimization Dashboard
This project contains sample data, SQL schema, ETL script, and Power BI guidance to build a Supply Chain & Inventory Optimization Dashboard.

## What's included
- `data/` - sample CSV datasets (inventory, suppliers, orders)
- `sql/schema.sql` - SQL schema for creating tables
- `etl/load_data.py` - Python script to load CSVs into a SQLite database and create useful views
- `powerbi/` - Power BI instructions, recommended DAX measures and report layout
- `dashboard/` - placeholder and guidance for PBIX file (Power BI desktop)
- `README.md` - this file
- `.gitignore`, `LICENSE`

## How to use
1. Install Python 3.8+ and required packages: `pip install pandas`
2. Run the ETL script: `python etl/load_data.py`
   - This creates `supply_chain.db` (SQLite) in the project root.
3. Open Power BI Desktop and connect to the generated SQLite database (or import the CSV files).
4. Follow `powerbi/PowerBI_instructions.md` for data model, KPIs and DAX measures.

If you want a GitHub-ready structure or need a PBIX, tell me and I will provide step-by-step PBIX build instructions and a recommended layout.

-- SQLite schema for Supply Chain Dashboard
DROP TABLE IF EXISTS inventory;
CREATE TABLE inventory (
    sku TEXT PRIMARY KEY,
    sku_name TEXT,
    warehouse TEXT,
    on_hand INTEGER,
    reorder_point INTEGER,
    lead_time_days INTEGER,
    unit_cost REAL
);

DROP TABLE IF EXISTS suppliers;
CREATE TABLE suppliers (
    supplier_id INTEGER PRIMARY KEY,
    supplier_name TEXT,
    lead_time_mean_days INTEGER,
    on_time_delivery_pct REAL,
    defect_rate_pct REAL
);

DROP TABLE IF EXISTS orders;
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    order_date TEXT,
    sku TEXT,
    quantity INTEGER,
    supplier_id INTEGER,
    status TEXT
);

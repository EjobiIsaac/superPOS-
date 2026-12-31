TABLES_SQL = """
CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, role TEXT NOT NULL,
    pin TEXT NOT NULL, active INTEGER DEFAULT 1, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS shifts(
    id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL, opened_at TEXT DEFAULT CURRENT_TIMESTAMP,
    closed_at TEXT, opening_float REAL DEFAULT 0, cash_sales REAL DEFAULT 0, momo_sales REAL DEFAULT 0,
    card_sales REAL DEFAULT 0, bank_sales REAL DEFAULT 0, credit_sales REAL DEFAULT 0,
    cash_drops REAL DEFAULT 0, expenses_paid REAL DEFAULT 0, expected_cash REAL DEFAULT 0,
    counted_cash REAL DEFAULT 0, variance REAL DEFAULT 0, status TEXT DEFAULT 'open', notes TEXT);
CREATE TABLE IF NOT EXISTS products(
    id INTEGER PRIMARY KEY AUTOINCREMENT, barcode TEXT UNIQUE, name TEXT NOT NULL, category TEXT DEFAULT 'General',
    base_unit TEXT DEFAULT 'Piece', cost_price REAL DEFAULT 0, sell_price REAL NOT NULL,
    wholesale_price REAL DEFAULT 0, stock_qty REAL DEFAULT 0, reorder_level REAL DEFAULT 10,
    vat_exempt INTEGER DEFAULT 0, active INTEGER DEFAULT 1, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS product_units(
    id INTEGER PRIMARY KEY AUTOINCREMENT, product_id INTEGER NOT NULL REFERENCES products(id) ON DELETE CASCADE,
    unit_name TEXT NOT NULL, barcode TEXT UNIQUE, multiplier REAL NOT NULL DEFAULT 1, sell_price REAL NOT NULL);
CREATE TABLE IF NOT EXISTS stock_batches(
    id INTEGER PRIMARY KEY AUTOINCREMENT, product_id INTEGER NOT NULL REFERENCES products(id) ON DELETE CASCADE,
    batch_no TEXT, expiry_date TEXT, qty_remaining REAL NOT NULL DEFAULT 0, cost_price REAL DEFAULT 0,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS stock_adjustments(
    id INTEGER PRIMARY KEY AUTOINCREMENT, product_id INTEGER NOT NULL, user_id INTEGER NOT NULL,
    adj_type TEXT NOT NULL, qty_change REAL NOT NULL, reason TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS suppliers(
    id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, phone TEXT, tin TEXT, address TEXT,
    balance REAL DEFAULT 0, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS purchases(
    id INTEGER PRIMARY KEY AUTOINCREMENT, grn_no TEXT UNIQUE, supplier_id INTEGER, invoice_no TEXT,
    total_amount REAL DEFAULT 0, amount_paid REAL DEFAULT 0, balance_due REAL DEFAULT 0,
    user_id INTEGER, notes TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS purchase_items(
    id INTEGER PRIMARY KEY AUTOINCREMENT, purchase_id INTEGER NOT NULL REFERENCES purchases(id) ON DELETE CASCADE,
    product_id INTEGER NOT NULL, qty REAL NOT NULL, unit_cost REAL NOT NULL, line_total REAL NOT NULL,
    batch_no TEXT, expiry_date TEXT);
CREATE TABLE IF NOT EXISTS customers(
    id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, phone TEXT, tin TEXT,
    credit_limit REAL DEFAULT 0, balance REAL DEFAULT 0, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS sales(
    id INTEGER PRIMARY KEY AUTOINCREMENT, receipt_no TEXT UNIQUE NOT NULL, shift_id INTEGER, user_id INTEGER,
    customer_id INTEGER, subtotal REAL DEFAULT 0, discount REAL DEFAULT 0, vat_amount REAL DEFAULT 0,
    total_amount REAL DEFAULT 0, pay_cash REAL DEFAULT 0, pay_momo REAL DEFAULT 0, pay_card REAL DEFAULT 0,
    pay_bank REAL DEFAULT 0, pay_credit REAL DEFAULT 0, change_given REAL DEFAULT 0,
    status TEXT DEFAULT 'completed', efris_fdn TEXT, efris_qr TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS sale_items(
    id INTEGER PRIMARY KEY AUTOINCREMENT, sale_id INTEGER NOT NULL REFERENCES sales(id) ON DELETE CASCADE,
    product_id INTEGER NOT NULL, unit_name TEXT DEFAULT 'Piece', multiplier REAL DEFAULT 1,
    qty REAL NOT NULL, unit_price REAL NOT NULL, cost_price REAL DEFAULT 0, discount REAL DEFAULT 0,
    line_total REAL NOT NULL, batch_id INTEGER);
CREATE TABLE IF NOT EXISTS parked_carts(
    id INTEGER PRIMARY KEY AUTOINCREMENT, label TEXT, items_json TEXT NOT NULL,
    user_id INTEGER, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS credit_payments(
    id INTEGER PRIMARY KEY AUTOINCREMENT, customer_id INTEGER NOT NULL, amount REAL NOT NULL,
    pay_method TEXT DEFAULT 'Cash', ref_no TEXT, user_id INTEGER, shift_id INTEGER,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS expenses(
    id INTEGER PRIMARY KEY AUTOINCREMENT, category TEXT NOT NULL, description TEXT, amount REAL NOT NULL,
    paid_from TEXT DEFAULT 'Till', user_id INTEGER, shift_id INTEGER, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS audit_log(
    id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, action TEXT NOT NULL, entity TEXT,
    entity_id INTEGER, details TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE INDEX IF NOT EXISTS idx_prod_barcode ON products(barcode);
CREATE INDEX IF NOT EXISTS idx_unit_barcode ON product_units(barcode);
CREATE INDEX IF NOT EXISTS idx_batch_expiry ON stock_batches(expiry_date);
CREATE INDEX IF NOT EXISTS idx_sales_date ON sales(created_at);
"""

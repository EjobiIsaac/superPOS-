import sqlite3, hashlib, os, datetime
from schema import TABLES_SQL

DATA_DIR = os.path.join(os.environ.get("PROGRAMDATA", os.path.expanduser("~")), "SavvySoft", "SavvySuperPOS")
os.makedirs(DATA_DIR, exist_ok=True)
DB = os.path.join(DATA_DIR, "superpos.db")

def conn():
    c = sqlite3.connect(DB, timeout=10.0)
    c.row_factory = sqlite3.Row
    c.execute("PRAGMA journal_mode=WAL;")
    c.execute("PRAGMA synchronous=FULL;")
    c.execute("PRAGMA foreign_keys=ON;")
    c.execute("PRAGMA busy_timeout=5000;")
    return c

def hash_pin(pin):
    return hashlib.sha256(str(pin).strip().encode()).hexdigest()

DEFAULT_SETTINGS = {
    "business_name": "My Supermarket", "phone": "", "location": "", "tin": "",
    "currency": "UGX", "vat_enabled": "1", "vat_rate": "18", "vat_inclusive": "1",
    "receipt_size": "80", "receipt_footer": "Thank you, come again!",
    "low_stock_level": "10", "expiry_alert_days": "7", "allow_negative_stock": "0",
    "discount_limit": "10", "void_needs_pin": "1", "auto_print": "1",
    "pay_cash": "1", "pay_momo": "1", "pay_card": "1", "pay_bank": "1", "pay_credit": "1",
    "efris_enabled": "0", "efris_device_no": "",
}

def init_db():
    c = conn()
    try:
        c.executescript(TABLES_SQL)
        for k, v in DEFAULT_SETTINGS.items():
            c.execute("INSERT OR IGNORE INTO settings VALUES(?,?)", (k, v))
        if c.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
            c.execute("INSERT INTO users(name,role,pin) VALUES(?,?,?)", ("Boss", "boss", hash_pin("1234")))
        c.commit()
    finally:
        c.close()

def log_audit(c, user_id, action, entity="", entity_id=None, details=""):
    c.execute("INSERT INTO audit_log(user_id,action,entity,entity_id,details) VALUES(?,?,?,?,?)",
              (user_id, action, entity, entity_id, str(details)))

def get_settings():
    c = conn()
    try:
        return {r["key"]: r["value"] for r in c.execute("SELECT key,value FROM settings").fetchall()}
    finally:
        c.close()

def save_settings(data: dict):
    c = conn()
    try:
        for k, v in data.items():
            if k in DEFAULT_SETTINGS:
                c.execute("INSERT INTO settings VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=?", (k, str(v), str(v)))
        c.commit()
        return {"ok": True, "message": "✅ Settings saved"}
    finally:
        c.close()

def backup_db():
    bdir = os.path.join(DATA_DIR, "backups")
    os.makedirs(bdir, exist_ok=True)
    dest = os.path.join(bdir, f"superpos_{datetime.datetime.now():%Y%m%d_%H%M%S}.db")
    src = conn()
    try:
        dst = sqlite3.connect(dest)
        src.backup(dst)
        dst.close()
        return {"ok": True, "path": dest}
    finally:
        src.close()

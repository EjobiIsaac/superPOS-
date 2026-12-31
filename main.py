import sys, os, webview
from savvy_guard import install_crash_guard

install_crash_guard("Savvy SuperPOS")

from savvy_license import check_license, activate_key
from database import init_db, get_settings, save_settings, backup_db, conn, hash_pin

def resource_path(rel):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, rel)

class Api:
    def license_status(self):
        return check_license()

    def activate(self, key):
        ok = activate_key(key)
        return {"ok": ok, "status": check_license(), "message": "✅ Activated!" if ok else "❌ Invalid Key"}

    def get_settings(self):
        return get_settings()

    def save_settings(self, data):
        return save_settings(data)

    def backup_now(self):
        return backup_db()

    def login(self, pin):
        lic = check_license()
        if lic["status"] in ("expired", "tampered"):
            return {"error": lic.get("message", "🔒 License expired. Please activate.")}
        c = conn()
        try:
            u = c.execute("SELECT id,name,role FROM users WHERE pin=? AND active=1", (hash_pin(pin),)).fetchone()
            return dict(u) if u else {"error": "❌ Wrong PIN"}
        finally:
            c.close()

if __name__ == "__main__":
    init_db()
    webview.create_window("🛒 Savvy SuperPOS", resource_path(os.path.join("ui", "index.html")), js_api=Api(), width=1200, height=800)
    webview.start()

# 🛒 Savvy SuperPOS

**Zero-Data-Loss Supermarket POS, Inventory & Accounting System**  
Built by **Savvy Soft Technologies** (Seeta–Mukono, Uganda).

---

## 🚀 Core 8-Module Architecture

1. **Login & Shifts:** Role-based PIN login (Boss, Manager, Cashier), shift opening float, mid-shift cash drops, and Z-Report cash drawer reconciliation.
2. **POS Selling Till:** Instant barcode scanning, multi-unit selling (Piece, Dozen, Carton), cart park/hold, split payments (Cash, MTN/Airtel MoMo, Card, Bank, Credit), void/discount PIN overrides, and 80mm/58mm thermal receipts.
3. **Products, Stock, Units & Expiry:** Product catalog, multi-unit conversions, FEFO batch & expiry date tracking, low-stock alerts, and stock adjustments.
4. **Purchases & Suppliers:** Supplier directory, Goods Received Notes (GRN), cost price updates, batch/expiry intake, and supplier balances.
5. **Customers & Credit:** Customer profiles, credit limits, credit sales tracking, partial/full debt repayments, and customer statements.
6. **Money & Accounting:** Daily cashbook, operating expenses (rent, power, wages, transport), till-to-safe transfers, and profit tracking.
7. **Reports & Audit:** Daily/monthly sales summaries, fast/slow-moving items, expiry & low-stock reports, cashier variance, and an immutable audit log.
8. **System & EFRIS-Ready:** Business profile, URA TIN, VAT inclusive/exclusive rules, one-click SQLite backups, offline license activation (`SUPERPOS`), crash guard, and URA EFRIS tax data readiness.

---

## 🛡️ Zero-Data-Loss & Protection Architecture

* **SQLite WAL + FULL Sync:** Database (`superpos.db`) runs in Write-Ahead Logging mode with `synchronous=FULL` to protect transactions against sudden power cuts.
* **Safe Data Storage:** Stored in `C:\ProgramData\SavvySoft\SavvySuperPOS\` so software upgrades never overwrite shop records.
* **Savvy Crash Guard (`savvy_guard.py`):** Catches main and background thread errors, logs tracebacks to `~/SavvySoft_Logs/`, and alerts the operator safely.
* **Savvy License (`savvy_license.py`):** Hardware-locked offline HMAC-SHA256 licensing with a 14-day trial, anti-clock-tampering seal, and Day-1 activation inside Settings.

---

## 📂 Repository Structure

```text
SavvySuperPOS/
├── .github/workflows/build.yml   # Auto-builds Windows installer on push to main
├── ui/
│   └── index.html                # 8-module desktop interface
├── main.py                       # PyWebView entry point & API bridge
├── database.py                   # SQLite connection, WAL setup, settings & backups
├── schema.py                     # Complete 8-module database schema
├── savvy_guard.py                # Global & thread crash guard
├── savvy_license.py              # Offline hardware-locked license validator
├── make_icon.py                  # Auto-generates multi-size Windows icon.ico
├── requirements.txt              # Python dependencies
└── installer.iss                 # Inno Setup Windows installer script
```

---

## ⚙️ Build & Release (GitHub Actions)

1. Add `MASTER_SECRET` under **Settings → Secrets and variables → Actions**.
2. Push changes to `main`—GitHub Actions automatically generates `icon.ico`, compiles with PyInstaller, packages with Inno Setup, and updates `SavvySuperPOS_Setup.exe` under **Releases (`latest`)**.

---

## 📞 Support & Licensing

**Savvy Soft Technologies** — Seeta–Mukono, Uganda  
📱 Tel / WhatsApp: `0770 960 837` / `0702 788 215`  
🔑 Default Boss PIN on fresh install: `1234` *(change immediately after first login)*

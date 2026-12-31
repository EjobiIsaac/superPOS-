import sys
import threading
import traceback
import datetime
from pathlib import Path
import tkinter as tk
from tkinter import messagebox

def install_crash_guard(product_name="Savvy SuperPOS", root=None):
    log_dir = Path.home() / "SavvySoft_Logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / f"{product_name.replace(' ', '_')}_errors.log"

    def _log_and_notify(exc_type, exc_value, exc_tb):
        if issubclass(exc_type, KeyboardInterrupt):
            sys.__excepthook__(exc_type, exc_value, exc_tb)
            return
        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        details = "".join(traceback.format_exception(exc_type, exc_value, exc_tb))
        try:
            if log_file.exists() and log_file.stat().st_size > 1_000_000:
                log_file.replace(log_file.with_suffix(".old.log"))
            with open(log_file, "a", encoding="utf-8") as f:
                f.write(f"\n{'='*50}\n[{ts}] {product_name}\n{details}")
        except Exception:
            pass
        try:
            r = root if root is not None else tk.Tk()
            if root is None:
                r.withdraw()
            messagebox.showerror(
                f"{product_name} — Safe Error Catch",
                f"An unexpected issue was safely caught and logged.\n\n"
                f"Details: {exc_value}\n\n"
                f"Log saved to:\n{log_file}\n\n"
                f"Savvy Soft Support: 0770 960 837 / 0702 788 215",
            )
            if root is None:
                r.destroy()
        except Exception:
            pass

    sys.excepthook = _log_and_notify
    threading.excepthook = lambda args: _log_and_notify(
        args.exc_type, args.exc_value, args.exc_traceback
    )
    if root is not None:
        root.report_callback_exception = _log_and_notify

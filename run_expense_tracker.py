"""
Expense Tracker - Launcher
--------------------------
Run this file and the Expense Tracker webpage opens in your default browser.

Run:  python run_expense_tracker.py
Keep this file in the SAME folder as expense_tracker.html
"""

import os
import sys
import webbrowser
from pathlib import Path

HTML_FILE = Path(os.path.dirname(os.path.abspath(__file__))) / "expense_tracker.html"


def main():
    if not HTML_FILE.exists():
        print("Error: expense_tracker.html not found.")
        print(f"Put it in the same folder as this file: {HTML_FILE.parent}")
        sys.exit(1)

    print("Starting Expense Tracker...")
    opened = webbrowser.open(HTML_FILE.as_uri())

    if opened:
        print("Opened in your default browser.")
    else:
        print("Could not open the browser automatically.")
        print(f"Open this link manually: {HTML_FILE.as_uri()}")


if __name__ == "__main__":
    main()

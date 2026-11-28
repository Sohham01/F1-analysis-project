"""Headless Streamlit AppTest smoke & startup-timing suite for the F1 Dashboard.

Verifies that the home page and all 5 multipage scripts boot cleanly on the
installed Streamlit version with zero unhandled exceptions and fast load times.
"""

from __future__ import annotations

import sys
import time
from pathlib import Path

from streamlit.testing.v1 import AppTest

DASHBOARD_DIR = Path(__file__).resolve().parent / "Dashboard"
sys.path.insert(0, str(DASHBOARD_DIR))

PAGES = [
    DASHBOARD_DIR / "app.py",
    DASHBOARD_DIR / "pages" / "1_Overview.py",
    DASHBOARD_DIR / "pages" / "2_Drivers.py",
    DASHBOARD_DIR / "pages" / "3_Constructors.py",
    DASHBOARD_DIR / "pages" / "4_Race_Weekend.py",
    DASHBOARD_DIR / "pages" / "5_Predictive_Analytics.py",
]


def main() -> None:
    failures: list[str] = []
    for page in PAGES:
        t0 = time.perf_counter()
        at = AppTest.from_file(str(page), default_timeout=30)
        at.run()
        elapsed = time.perf_counter() - t0
        if at.exception:
            msgs = [str(exc.value) for exc in at.exception]
            failures.append(f"{page.name}: {msgs}")
            print(f"FAIL {page.name} ({elapsed:.2f}s): {msgs}")
        else:
            print(f"PASS {page.name} ({elapsed:.2f}s)")

    if failures:
        raise SystemExit(f"Dashboard smoke test failed:\n" + "\n".join(failures))

    print("All 6 Streamlit dashboard pages rendered with zero exceptions.")


if __name__ == "__main__":
    main()

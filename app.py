# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from stock_simulator.app import main


if __name__ == "__main__":
    raise SystemExit(main())

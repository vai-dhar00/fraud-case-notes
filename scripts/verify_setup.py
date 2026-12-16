"""Phase 0 smoke test: right Python, libraries installed, data in place."""
import sys
from importlib.metadata import version

import pandas as pd

from fraudnotes.config import RAW_DIR

PACKAGES = ["pandas", "numpy", "scikit-learn", "lightgbm", "shap", "pyarrow"]


def main() -> None:
    print(f"Python {sys.version.split()[0]} at {sys.executable}")
    for pkg in PACKAGES:
        print(f"  {pkg:<14}{version(pkg)}")

    import lightgbm  # noqa: F401  # a real import catches the libomp problem

    for name in ["fraudTrain.csv", "fraudTest.csv"]:
        df = pd.read_csv(RAW_DIR / name, usecols=["is_fraud"])
        print(f"\n{name}: {len(df):,} rows")


if __name__ == "__main__":
    main()
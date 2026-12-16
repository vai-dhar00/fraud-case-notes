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
        df = pd.read_csv(
            RAW_DIR / name,
            usecols=["trans_date_trans_time", "is_fraud"],
            parse_dates=["trans_date_trans_time"],
        )
        fraud_rate = df["is_fraud"].mean()
        first = df["trans_date_trans_time"].min()
        last = df["trans_date_trans_time"].max()

        print(f"\n{name}: {len(df):,} rows")
        print(f"  fraud rate:        {fraud_rate:.3%}")
        print(f"  first transaction: {first}")
        print(f"  last transaction:  {last}")


if __name__ == "__main__":
    main()
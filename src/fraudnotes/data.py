"""Load the raw Sparkov CSVs and return a cleaned table."""
import pandas as pd

from fraudnotes.config import RAW_DIR

# Personal columns we never use: not as features, never sent to the agent.
DROP_COLUMNS = [
    "first", "last", "gender", "street", "city", "state", "zip", "job", "dob",
    "unix_time",  # same event as trans_date_trans_time; keep only one
]


def load_clean(name: str) -> pd.DataFrame:
    """Read one raw CSV (e.g. 'fraudTrain.csv') and return the cleaned table."""
    df = pd.read_csv(RAW_DIR / name, index_col=0, parse_dates=["trans_date_trans_time"])
    df = df.drop(columns=DROP_COLUMNS)
    df["merchant"] = df["merchant"].str.removeprefix("fraud_")
    df["cc_num"] = df["cc_num"].astype(str)
    df = df.sort_values("trans_date_trans_time").reset_index(drop=True)
    return df
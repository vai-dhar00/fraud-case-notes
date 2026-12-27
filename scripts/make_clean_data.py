"""Write cleaned train and test tables to data/processed/ as Parquet."""
from fraudnotes.config import PROCESSED_DIR
from fraudnotes.data import load_clean

FILES = [("fraudTrain.csv", "train.parquet"), ("fraudTest.csv", "test.parquet")]

for raw_name, out_name in FILES:
    df = load_clean(raw_name)
    df.to_parquet(PROCESSED_DIR / out_name, index=False)
    print(f"{out_name}: {len(df):,} rows, {df.shape[1]} columns")
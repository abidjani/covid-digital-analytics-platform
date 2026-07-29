from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
PARQUET_PATH = BASE_DIR / "data" / "processed" / "analytics_parquet"

def load_data():
    df = pd.read_parquet(PARQUET_PATH)

    # Make all missing values JSON-compatible
    df = df.astype(object)
    df = df.where(pd.notnull(df), None)

    return df
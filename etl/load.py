from pathlib import Path


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Processed data directory
PROCESSED_DATA_PATH = BASE_DIR / "data" / "processed"


def export_parquet(analytics_df):
    """
    Export the final analytics dataset as a Parquet file.
    """

    output_path = PROCESSED_DATA_PATH / "analytics_parquet"

    analytics_df.coalesce(1).write \
        .mode("overwrite") \
        .parquet(str(output_path))

    print("\n====================================")
    print("Parquet exported successfully.")
    print(f"Location: {output_path}")
    print("====================================")


def read_parquet(spark):
    """
    Read the exported Parquet dataset.
    """

    parquet_path = PROCESSED_DATA_PATH / "analytics_parquet"

    parquet_df = spark.read.parquet(str(parquet_path))

    return parquet_df


def show_parquet_summary(parquet_df):
    """
    Display summary of the Parquet dataset.
    """

    print("\n====================================")
    print("PARQUET DATASET SUMMARY")
    print("====================================")

    print(f"Rows: {parquet_df.count()}")
    print(f"Columns: {len(parquet_df.columns)}")

    parquet_df.printSchema()

    parquet_df.show(10, truncate=False)
from pathlib import Path
# Project root folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Raw data folder
RAW_DATA_PATH = BASE_DIR / "data" / "raw"

def read_covid_data(spark):
    return (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(str(RAW_DATA_PATH / "covid_analytics_monthly.csv"))
    )
def read_vaccination_data(spark):
    return (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(str(RAW_DATA_PATH / "vaccination_analytics_monthly.csv"))
    )
def read_mobility_data(spark):
    return (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(str(RAW_DATA_PATH / "mobility_analytics_monthly.csv"))
    )
def read_cybersecurity_data(spark):
    return (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(str(RAW_DATA_PATH / "cybersecurity_analytics.csv"))
    )
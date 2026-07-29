from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum
spark = (
    SparkSession.builder
    .appName("Testing")
    .getOrCreate()
)

covid_df = (
    spark.read
    .option("header",True)\
    .option("inferSchema",True)
    .csv("data/raw/covid_analytics_monthly.csv")
)
print(covid_df.columns) 
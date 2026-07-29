from pyspark.sql import SparkSession
def create_spark_session():
    spark = (
        SparkSession.builder
        .appName("COVID Digital Analytics Platform")
        .getOrCreate()
    )
    return spark
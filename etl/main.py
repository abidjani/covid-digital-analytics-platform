from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum,count, when 

# first we will create a spark session for our entire project
spark = (
    SparkSession.builder
    .appName("COVID Digital Analytics Platform")
    .getOrCreate()
)

#now we will add all 4 datasets we have

# Read covid csv
covid_df = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv("data/raw/covid_analytics_monthly.csv")
)

# Read Vaccination csv
vaccination_df = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv("data/raw/vaccination_analytics_monthly.csv")
)

# Read Mobility dataset
mobility_df = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv("data/raw/mobility_analytics_monthly.csv")
)

# Read Cybersecurity dataset
cybersecurity_df = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv("data/raw/cybersecurity_analytics.csv")
)

#first we will check the null values from covid_df
covid_df.select([
    sum(col(column).isNull().cast("int")).alias(column)
    for column in covid_df.columns
]).show()

#now the second transformation is to check the duplication in covid csv

total_rows = covid_df.count()
unique_rows = covid_df.dropDuplicates().count()

duplicate_rows = total_rows - unique_rows

print(f"Total rows: {total_rows}")
print(f"Unique rows: {unique_rows}")
print(f"Duplicate rows: {duplicate_rows}")

#for joining this dataset we will use date
# month or country so lets check it first
covid_df.select("COUNTRY", "YEAR", "MONTH").show(10, truncate=False)

#we will see unique rows now
covid_df.select("COUNTRY").distinct().show()

#lets see total countries now
print("Total countries:", covid_df.select("COUNTRY").distinct().count())

#now we will check the countries year and mont schma
# or datatype becasue we wil use for joins
covid_df.printSchema()

#now we will do the same work with vaccination dataset
# working with vaccination dataset

print("Vaccination Dataset")
print(f"Rows: {vaccination_df.count()}")
print(f"Columns: {len(vaccination_df.columns)}")

# lets check for null values
vaccination_df.select([
    sum(col(column).isNull().cast("int")).alias(column)
    for column in vaccination_df.columns
]).show()

#checing for duplicats
total_rows = vaccination_df.count()
unique_rows = vaccination_df.dropDuplicates().count()

print(f"Total rows are:{total_rows}")
print(f"Unique rows are:{unique_rows}")
print(f"Duplicate rows: {total_rows - unique_rows}")

#we will check the schema for vaccinatin to see the columns data types
vaccination_df.printSchema()

#now we will see the join columns
vaccination_df.select(
    "COUNTRY",
    "YEAR",
    "MONTH"
).show(10, truncate=False)

# mobility data set

print("MobilityData set start here")
print(f"Rows: {mobility_df.count()}")
print(f"Columns: {len(mobility_df.columns)}")

# Check for null values
mobility_df.select([
    sum(col(column).isNull().cast("int")).alias(column)
    for column in mobility_df.columns
]).show()

# Check for duplicate rows
total_rows = mobility_df.count()
unique_rows = mobility_df.dropDuplicates().count()

print(f"Total rows: {total_rows}")
print(f"Unique rows: {unique_rows}")
print(f"Duplicate rows: {total_rows - unique_rows}")

# Display schema
mobility_df.printSchema()

# Preview join keys
mobility_df.select(
    "COUNTRY",
    "YEAR",
    "MONTH"
).show(10, truncate=False)

# cyber security data set

print("Cybersecurity Dataset")
print(f"Rows: {cybersecurity_df.count()}")
print(f"Columns: {len(cybersecurity_df.columns)}")

# Check for null values
cybersecurity_df.select([
    sum(col(column).isNull().cast("int")).alias(column)
    for column in cybersecurity_df.columns
]).show()

# Check for duplicate rows
total_rows = cybersecurity_df.count()
unique_rows = cybersecurity_df.dropDuplicates().count()

print(f"Total rows: {total_rows}")
print(f"Unique rows: {unique_rows}")
print(f"Duplicate rows: {total_rows - unique_rows}")

# Display schema
cybersecurity_df.printSchema()

# Preview join keys
cybersecurity_df.select(
    "COUNTRY",
    "YEAR"
).show(10, truncate=False)

# stop spark session
# spark.stop()

#now we will start transformation 
# ==========================================
# Transformation starts here
# ==========================================

# selecting required columns from covid dataset
covid_df = covid_df.select(
    "COUNTRY",
    "YEAR",
    "MONTH",
    "MONTH_NAME",
    "MONTHLY_NEW_CASES",
    "MONTHLY_NEW_DEATHS",
    "MONTHLY_NEW_RECOVERED",
    "TOTAL_CONFIRMED",
    "TOTAL_DEATHS",
    "TOTAL_RECOVERED",
    "TOTAL_ACTIVE"
)

# selecting required columns from vaccination dataset
vaccination_df = vaccination_df.select(
    "COUNTRY",
    "YEAR",
    "MONTH",
    "MONTH_NAME",
    "TOTAL_VACCINATIONS",
    "PEOPLE_VACCINATED",
    "PEOPLE_FULLY_VACCINATED",
    "DAILY_VACCINATIONS"
)

# selecting required columns from mobility dataset
mobility_df = mobility_df.select(
    "COUNTRY",
    "YEAR",
    "MONTH",
    "MONTH_NAME",
    "GROCERY_AND_PHARMACY_CHANGE_PERC",
    "PARKS_CHANGE_PERC",
    "RESIDENTIAL_CHANGE_PERC",
    "RETAIL_AND_RECREATION_CHANGE_PERC",
    "TRANSIT_STATIONS_CHANGE_PERC",
    "WORKPLACES_CHANGE_PERC"
)

# selecting required columns from cybersecurity dataset
cybersecurity_df = cybersecurity_df.select(
    "COUNTRY",
    "YEAR",
    "TOTAL_INCIDENTS",
    "TOTAL_FINANCIAL_LOSS_MILLION",
    "TOTAL_AFFECTED_USERS",
    "AVG_RESOLUTION_TIME_HOURS"
)

covid_df.printSchema()
vaccination_df.printSchema()
mobility_df.printSchema()
cybersecurity_df.printSchema()

#now we are doing the join so i will use left join 
#our main dataset is covid so it will be alwsy consider as a left 
# joining covid and vaccination datasets
covid_vaccination_df = covid_df.join(
    vaccination_df,
    on=["COUNTRY", "YEAR", "MONTH"],
    how="left"
)

#lets see how it looks now 
print("COVID rows:", covid_df.count())
print("COVID + Vaccination rows:", covid_vaccination_df.count())
covid_vaccination_df.printSchema()
covid_vaccination_df.show(10, truncate=False)

#when we check the schema we have two months names so we will drop one from them
covid_vaccination_df = covid_vaccination_df.drop(vaccination_df["MONTH_NAME"])
#now lets check it again 
covid_vaccination_df.printSchema()

# its looking fine 
# now lets join mobility with our covid_vaccination_table
# joining mobility dataset

covid_vaccination_mobility_df  = covid_vaccination_df.join(
    mobility_df,
    on=["COUNTRY","YEAR", "MONTH"],
    how = "left"
)
# lets see the result 
print("COVID + Vaccination rows:", covid_vaccination_df.count())
print("COVID + Vaccination + Mobility rows:", covid_vaccination_mobility_df.count())
covid_vaccination_mobility_df.printSchema()
covid_vaccination_mobility_df.show(10, truncate=False)

## removing duplicate month name column
covid_vaccination_mobility_df = covid_vaccination_mobility_df.drop(
    mobility_df["MONTH_NAME"]
)
covid_vaccination_mobility_df.printSchema()

#lets combine those three with cybersecurity kaggle dataset 
analytics_df = covid_vaccination_mobility_df.join(
    cybersecurity_df,
    on=["COUNTRY", "YEAR"],
    how="left"
)
print("Rows after final join:", analytics_df.count())

analytics_df.printSchema()

analytics_df.show(10, truncate=False)

analytics_df.printSchema()
# now we have done with join
#we will check null values how many we have in each columnanalytics_df.select([
    
# checking which records have cybersecurity data
analytics_df.filter(col("TOTAL_INCIDENTS").isNotNull()) \
    .select(
        "COUNTRY",
        "YEAR",
        "TOTAL_INCIDENTS",
        "TOTAL_FINANCIAL_LOSS_MILLION",
        "TOTAL_AFFECTED_USERS",
        "AVG_RESOLUTION_TIME_HOURS"
    ) \
    .show(50, truncate=False)

cybersecurity_df.groupBy("COUNTRY", "YEAR") \
    .count() \
    .filter(col("count") > 1) \
    .show(truncate=False)


analytics_df.filter(col("COUNTRY") == "China") \
    .filter(col("YEAR") == 2021) \
    .select(
        "COUNTRY",
        "YEAR",
        "MONTH",
        "MONTH_NAME",
        "TOTAL_INCIDENTS"
    ) \
    .orderBy("MONTH") \
    .show(20, truncate=False)





# analytics_df.coalesce(1).write \
#     .mode("overwrite") \
#     .parquet(
#         r"E:\learn_data_engineering_practice\accenture bootcamp\Main Project\covid-digital-analytics-platform\data\processed\analytics_parquet"
#     )

# print("Parquet exported successfully.")

parquet_df = spark.read.parquet(
    r"E:\learn_data_engineering_practice\accenture bootcamp\Main Project\covid-digital-analytics-platform\data\processed\analytics_parquet"
)
parquet_df.printSchema()
parquet_df.show(5)

# Total rows
parquet_df.count()

# Total columns
len(parquet_df.columns)

# Show first 10 rows
parquet_df.show(10, truncate=False)
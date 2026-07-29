# ==========================================
# Spark Session
# ==========================================

from spark_session import create_spark_session

# ==========================================
# Extract
# ==========================================

from extract import (
    read_covid_data,
    read_vaccination_data,
    read_mobility_data,
    read_cybersecurity_data
)

# ==========================================
# Validate
# ==========================================

from validate import (
    print_dataset_info,
    check_null_values,
    check_duplicate_rows,
    preview_join_columns,
    show_unique_values,
    count_unique_values,
    print_schema
)

# ==========================================
# Transform
# ==========================================

from transform import (
    select_covid_columns,
    select_vaccination_columns,
    select_mobility_columns,
    select_cybersecurity_columns,
    join_covid_vaccination,
    join_mobility,
    join_cybersecurity,
    show_join_summary,
    check_cybersecurity_data,
    check_duplicate_country_year,
    preview_country
)

# ==========================================
# Load
# ==========================================

from load import (
    export_parquet,
    read_parquet,
    show_parquet_summary
)


def main():

    # ==========================================
    # Create Spark Session
    # ==========================================

    spark = create_spark_session()

    # ==========================================
    # Extract
    # ==========================================

    covid_df = read_covid_data(spark)
    vaccination_df = read_vaccination_data(spark)
    mobility_df = read_mobility_data(spark)
    cybersecurity_df = read_cybersecurity_data(spark)

    # ==========================================
    # Validate COVID
    # ==========================================

    print_dataset_info(covid_df, "COVID")
    check_null_values(covid_df)
    check_duplicate_rows(covid_df)
    preview_join_columns(covid_df, ["COUNTRY", "YEAR", "MONTH"])
    show_unique_values(covid_df, "COUNTRY")
    count_unique_values(covid_df, "COUNTRY")
    print_schema(covid_df)

    # ==========================================
    # Validate Vaccination
    # ==========================================

    print_dataset_info(vaccination_df, "Vaccination")
    check_null_values(vaccination_df)
    check_duplicate_rows(vaccination_df)
    preview_join_columns(vaccination_df, ["COUNTRY", "YEAR", "MONTH"])
    print_schema(vaccination_df)

    # ==========================================
    # Validate Mobility
    # ==========================================

    print_dataset_info(mobility_df, "Mobility")
    check_null_values(mobility_df)
    check_duplicate_rows(mobility_df)
    preview_join_columns(mobility_df, ["COUNTRY", "YEAR", "MONTH"])
    print_schema(mobility_df)

    # ==========================================
    # Validate Cybersecurity
    # ==========================================

    print_dataset_info(cybersecurity_df, "Cybersecurity")
    check_null_values(cybersecurity_df)
    check_duplicate_rows(cybersecurity_df)
    preview_join_columns(cybersecurity_df, ["COUNTRY", "YEAR"])
    print_schema(cybersecurity_df)

    # ==========================================
    # Transform
    # ==========================================

    covid_df = select_covid_columns(covid_df)
    vaccination_df = select_vaccination_columns(vaccination_df)
    mobility_df = select_mobility_columns(mobility_df)
    cybersecurity_df = select_cybersecurity_columns(cybersecurity_df)

    # ==========================================
    # Join COVID + Vaccination
    # ==========================================

    covid_vaccination_df = join_covid_vaccination(
        covid_df,
        vaccination_df
    )

    show_join_summary(
        covid_vaccination_df,
        "COVID + Vaccination"
    )

    # ==========================================
    # Join Mobility
    # ==========================================

    covid_vaccination_mobility_df = join_mobility(
        covid_vaccination_df,
        mobility_df
    )

    show_join_summary(
        covid_vaccination_mobility_df,
        "COVID + Vaccination + Mobility"
    )

    # ==========================================
    # Join Cybersecurity
    # ==========================================

    analytics_df = join_cybersecurity(
        covid_vaccination_mobility_df,
        cybersecurity_df
    )

    show_join_summary(
        analytics_df,
        "Final Analytics Dataset"
    )

    # ==========================================
    # Extra Validation
    # ==========================================

    check_cybersecurity_data(analytics_df)
    check_duplicate_country_year(cybersecurity_df)
    preview_country(analytics_df, "China", 2021)

    # ==========================================
    # Load
    # ==========================================

    export_parquet(analytics_df)

    parquet_df = read_parquet(spark)
    show_parquet_summary(parquet_df)

    spark.stop()

if __name__ == "__main__":
    main()
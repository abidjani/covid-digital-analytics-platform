from pyspark.sql.functions import col


def select_covid_columns(covid_df):
    """
    Select required columns from COVID dataset.
    """

    return covid_df.select(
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


def select_vaccination_columns(vaccination_df):
    """
    Select required columns from vaccination dataset.
    """

    return vaccination_df.select(
        "COUNTRY",
        "YEAR",
        "MONTH",
        "MONTH_NAME",
        "TOTAL_VACCINATIONS",
        "PEOPLE_VACCINATED",
        "PEOPLE_FULLY_VACCINATED",
        "DAILY_VACCINATIONS"
    )


def select_mobility_columns(mobility_df):
    """
    Select required columns from mobility dataset.
    """

    return mobility_df.select(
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


def select_cybersecurity_columns(cybersecurity_df):
    """
    Select required columns from cybersecurity dataset.
    """

    return cybersecurity_df.select(
        "COUNTRY",
        "YEAR",
        "TOTAL_INCIDENTS",
        "TOTAL_FINANCIAL_LOSS_MILLION",
        "TOTAL_AFFECTED_USERS",
        "AVG_RESOLUTION_TIME_HOURS"
    )


def join_covid_vaccination(covid_df, vaccination_df):
    """
    Join COVID and Vaccination datasets.
    """

    covid_vaccination_df = covid_df.join(
        vaccination_df,
        on=["COUNTRY", "YEAR", "MONTH"],
        how="left"
    )

    covid_vaccination_df = covid_vaccination_df.drop(
        vaccination_df["MONTH_NAME"]
    )

    return covid_vaccination_df


def join_mobility(covid_vaccination_df, mobility_df):
    """
    Join Mobility dataset.
    """

    covid_vaccination_mobility_df = covid_vaccination_df.join(
        mobility_df,
        on=["COUNTRY", "YEAR", "MONTH"],
        how="left"
    )

    covid_vaccination_mobility_df = covid_vaccination_mobility_df.drop(
        mobility_df["MONTH_NAME"]
    )

    return covid_vaccination_mobility_df


def join_cybersecurity(covid_vaccination_mobility_df, cybersecurity_df):
    """
    Join Cybersecurity dataset.
    """

    analytics_df = covid_vaccination_mobility_df.join(
        cybersecurity_df,
        on=["COUNTRY", "YEAR"],
        how="left"
    )

    return analytics_df


def show_join_summary(df, title):
    """
    Display schema and sample records after a join.
    """

    print(f"\n{'=' * 60}")
    print(title)
    print(f"{'=' * 60}")

    print(f"Rows: {df.count()}")

    df.printSchema()

    df.show(10, truncate=False)


def check_cybersecurity_data(analytics_df):
    """
    Display records that contain cybersecurity information.
    """

    analytics_df.filter(
        col("TOTAL_INCIDENTS").isNotNull()
    ).select(
        "COUNTRY",
        "YEAR",
        "TOTAL_INCIDENTS",
        "TOTAL_FINANCIAL_LOSS_MILLION",
        "TOTAL_AFFECTED_USERS",
        "AVG_RESOLUTION_TIME_HOURS"
    ).show(50, truncate=False)


def check_duplicate_country_year(cybersecurity_df):
    """
    Check duplicate COUNTRY + YEAR combinations.
    """

    cybersecurity_df.groupBy(
        "COUNTRY",
        "YEAR"
    ).count().filter(
        col("count") > 1
    ).show(truncate=False)


def preview_country(analytics_df, country, year):
    """
    Preview analytics for a specific country.
    """

    analytics_df.filter(
        (col("COUNTRY") == country) &
        (col("YEAR") == year)
    ).select(
        "COUNTRY",
        "YEAR",
        "MONTH",
        "MONTH_NAME",
        "TOTAL_INCIDENTS"
    ).orderBy(
        "MONTH"
    ).show(20, truncate=False)
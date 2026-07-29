from pathlib import Path
import calendar
import pandas as pd
BASE_DIR = Path(__file__).resolve().parents[2]
PARQUET_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "analytics_parquet"
)

df = pd.read_parquet(PARQUET_PATH)


# ==========================================================
# BASE DATA
# ==========================================================

def get_latest_country_data():

    latest = (
        df.sort_values(["COUNTRY", "YEAR", "MONTH"])
        .groupby("COUNTRY")
        .tail(1)
    )

    return latest

def get_latest_mobility_data():

    mobility = df.dropna(
        subset=[
            "WORKPLACES_CHANGE_PERC",
            "RESIDENTIAL_CHANGE_PERC",
            "RETAIL_AND_RECREATION_CHANGE_PERC",
            "PARKS_CHANGE_PERC"
        ]
    )

    latest = (
        mobility.sort_values(["COUNTRY", "YEAR", "MONTH"])
        .groupby("COUNTRY")
        .tail(1)
    )

    return latest


# ==========================================================
# COVID KPI DATA
# ==========================================================

def get_covid_kpis():

    latest = get_latest_country_data()

    latest_year = latest["YEAR"].max()

    latest_month = (
        latest[latest["YEAR"] == latest_year]["MONTH"]
        .max()
    )

    latest_month_name = calendar.month_name[latest_month]

    latest_month_data = df[
        (df["YEAR"] == latest_year) &
        (df["MONTH"] == latest_month)
    ]

    top_cases_country = latest.loc[
        latest["TOTAL_CONFIRMED"].idxmax(),
        "COUNTRY"
    ]

    top_deaths_country = latest.loc[
        latest["TOTAL_DEATHS"].idxmax(),
        "COUNTRY"
    ]

    return {

        "confirmed": int(latest["TOTAL_CONFIRMED"].sum()),

        "deaths": int(latest["TOTAL_DEATHS"].sum()),

        "monthly_cases": int(
            latest_month_data["MONTHLY_NEW_CASES"].sum()
        ),

        "monthly_deaths": int(
            latest_month_data["MONTHLY_NEW_DEATHS"].sum()
        ),

        "countries": latest["COUNTRY"].nunique(),

        "latest_period": f"{latest_month_name} {latest_year}",

        "top_cases_country": top_cases_country,

        "top_deaths_country": top_deaths_country

    }


# ==========================================================
# CHART DATA
# ==========================================================

def get_monthly_cases():

    monthly = (
        df.groupby(["YEAR", "MONTH"], as_index=False)
        ["MONTHLY_NEW_CASES"]
        .sum()
        .sort_values(["YEAR", "MONTH"])
    )

    monthly["DATE"] = pd.to_datetime(
        monthly[["YEAR", "MONTH"]].assign(DAY=1)
    )

    return monthly


def get_monthly_deaths():

    monthly = (
        df.groupby(["YEAR", "MONTH"], as_index=False)
        ["MONTHLY_NEW_DEATHS"]
        .sum()
        .sort_values(["YEAR", "MONTH"])
    )

    monthly["DATE"] = pd.to_datetime(
        monthly[["YEAR", "MONTH"]].assign(DAY=1)
    )

    return monthly


def get_cases_vs_deaths():

    comparison = (
        df.groupby(["YEAR", "MONTH"], as_index=False)
        .agg(
            MONTHLY_NEW_CASES=("MONTHLY_NEW_CASES", "sum"),
            MONTHLY_NEW_DEATHS=("MONTHLY_NEW_DEATHS", "sum")
        )
        .sort_values(["YEAR", "MONTH"])
    )

    comparison["DATE"] = pd.to_datetime(
        comparison[["YEAR", "MONTH"]].assign(DAY=1)
    )

    return comparison


def get_top_cases(limit=10):

    latest = get_latest_country_data()

    top = (
        latest[["COUNTRY", "TOTAL_CONFIRMED"]]
        .sort_values(
            "TOTAL_CONFIRMED",
            ascending=False
        )
        .head(limit)
    )

    return top


def get_top_deaths(limit=10):

    latest = get_latest_country_data()

    top = (
        latest[["COUNTRY", "TOTAL_DEATHS"]]
        .sort_values(
            "TOTAL_DEATHS",
            ascending=False
        )
        .head(limit)
    )

    return top


def get_vaccination_progress(limit=10):

    latest = get_latest_country_data()

    vaccinated = (
        latest[
            [
                "COUNTRY",
                "PEOPLE_FULLY_VACCINATED"
            ]
        ]
        .sort_values(
            "PEOPLE_FULLY_VACCINATED",
            ascending=False
        )
        .head(limit)
    )

    return vaccinated

# ==========================================================
# MOBILITY KPI DATA
# ==========================================================

def get_mobility_kpis():

    latest = get_latest_mobility_data()

    latest_year = latest["YEAR"].max()

    latest_month = (
        latest[latest["YEAR"] == latest_year]["MONTH"]
        .max()
    )

    latest_month_name = calendar.month_name[int(latest_month)]

    top_workplace = latest.loc[
        latest["WORKPLACES_CHANGE_PERC"].idxmax(),
        "COUNTRY"
    ]

    top_residential = latest.loc[
        latest["RESIDENTIAL_CHANGE_PERC"].idxmax(),
        "COUNTRY"
    ]

    return {

        "workplace": round(
            latest["WORKPLACES_CHANGE_PERC"].mean(), 1
        ),

        "residential": round(
            latest["RESIDENTIAL_CHANGE_PERC"].mean(), 1
        ),

        "retail": round(
            latest["RETAIL_AND_RECREATION_CHANGE_PERC"].mean(), 1
        ),

        "parks": round(
            latest["PARKS_CHANGE_PERC"].mean(), 1
        ),

        "countries": latest["COUNTRY"].nunique(),

        "latest_period": f"{latest_month_name} {latest_year}",

        "top_workplace": top_workplace,

        "top_residential": top_residential

    }


# ==========================================================
# MOBILITY CHART DATA
# ==========================================================

def get_workplace_mobility():

    monthly = (
        df.dropna(subset=["WORKPLACES_CHANGE_PERC"])
        .groupby(["YEAR", "MONTH"], as_index=False)
        ["WORKPLACES_CHANGE_PERC"]
        .mean()
        .sort_values(["YEAR", "MONTH"])
    )

    monthly["DATE"] = pd.to_datetime(
        monthly[["YEAR", "MONTH"]].assign(DAY=1)
    )

    return monthly


def get_residential_mobility():

    monthly = (
        df.dropna(subset=["RESIDENTIAL_CHANGE_PERC"])
        .groupby(["YEAR", "MONTH"], as_index=False)
        ["RESIDENTIAL_CHANGE_PERC"]
        .mean()
        .sort_values(["YEAR", "MONTH"])
    )

    monthly["DATE"] = pd.to_datetime(
        monthly[["YEAR", "MONTH"]].assign(DAY=1)
    )

    return monthly


def get_retail_mobility():

    latest = get_latest_mobility_data()

    return (
        latest[
            [
                "COUNTRY",
                "RETAIL_AND_RECREATION_CHANGE_PERC"
            ]
        ]
        .sort_values(
            "RETAIL_AND_RECREATION_CHANGE_PERC",
            ascending=False
        )
        .head(10)
    )


def get_parks_mobility():

    latest = get_latest_mobility_data()

    return (
        latest[
            [
                "COUNTRY",
                "PARKS_CHANGE_PERC"
            ]
        ]
        .sort_values(
            "PARKS_CHANGE_PERC",
            ascending=False
        )
        .head(10)
    )


def get_mobility_comparison():

    comparison = (
        df.dropna(
            subset=[
                "WORKPLACES_CHANGE_PERC",
                "RESIDENTIAL_CHANGE_PERC"
            ]
        )
        .groupby(["YEAR", "MONTH"], as_index=False)
        .agg(
            WORKPLACES_CHANGE_PERC=(
                "WORKPLACES_CHANGE_PERC",
                "mean"
            ),
            RESIDENTIAL_CHANGE_PERC=(
                "RESIDENTIAL_CHANGE_PERC",
                "mean"
            )
        )
        .sort_values(["YEAR", "MONTH"])
    )

    comparison["DATE"] = pd.to_datetime(
        comparison[["YEAR", "MONTH"]].assign(DAY=1)
    )

    return comparison
# ==========================================================
# CYBERCRIME KPI DATA
# ==========================================================

def get_cybercrime_kpis():

    latest = get_latest_country_data()

    return {

        "incidents": int(
            latest["TOTAL_INCIDENTS"].fillna(0).sum()
        ),

        "financial_loss": round(
            latest["TOTAL_FINANCIAL_LOSS_MILLION"].fillna(0).sum(),
            2
        ),

        "affected_users": int(
            latest["TOTAL_AFFECTED_USERS"].fillna(0).sum()
        ),

        "avg_resolution": round(
            latest["AVG_RESOLUTION_TIME_HOURS"].fillna(0).mean(),
            1
        )

    }
# ==========================================================
# CYBERCRIME CHART DATA
# ==========================================================

def get_monthly_incidents():

    monthly = (
        df.groupby(["YEAR", "MONTH"], as_index=False)
        ["TOTAL_INCIDENTS"]
        .sum()
        .sort_values(["YEAR", "MONTH"])
    )

    monthly["DATE"] = pd.to_datetime(
        monthly[["YEAR", "MONTH"]].assign(DAY=1)
    )

    return monthly


def get_top_incidents(limit=10):

    latest = get_latest_country_data()

    return (
        latest[
            ["COUNTRY", "TOTAL_INCIDENTS"]
        ]
        .fillna(0)
        .sort_values(
            "TOTAL_INCIDENTS",
            ascending=False
        )
        .head(limit)
    )


def get_financial_loss(limit=10):

    latest = get_latest_country_data()

    return (
        latest[
            ["COUNTRY", "TOTAL_FINANCIAL_LOSS_MILLION"]
        ]
        .fillna(0)
        .sort_values(
            "TOTAL_FINANCIAL_LOSS_MILLION",
            ascending=False
        )
        .head(limit)
    )


def get_affected_users(limit=10):

    latest = get_latest_country_data()

    return (
        latest[
            ["COUNTRY", "TOTAL_AFFECTED_USERS"]
        ]
        .fillna(0)
        .sort_values(
            "TOTAL_AFFECTED_USERS",
            ascending=False
        )
        .head(limit)
    )


def get_resolution_time(limit=10):

    latest = get_latest_country_data()

    return (
        latest[
            ["COUNTRY", "AVG_RESOLUTION_TIME_HOURS"]
        ]
        .fillna(0)
        .sort_values(
            "AVG_RESOLUTION_TIME_HOURS",
            ascending=False
        )
        .head(limit)
    )

# ==========================================================
# VACCINATION KPI DATA
# ==========================================================

def get_vaccination_kpis():

    latest = get_latest_country_data()

    latest_year = latest["YEAR"].max()

    latest_month = (
        latest[latest["YEAR"] == latest_year]["MONTH"]
        .max()
    )

    latest_month_name = calendar.month_name[latest_month]

    top_vaccinated_country = latest.loc[
        latest["TOTAL_VACCINATIONS"].idxmax(),
        "COUNTRY"
    ]

    top_fully_vaccinated_country = latest.loc[
        latest["PEOPLE_FULLY_VACCINATED"].idxmax(),
        "COUNTRY"
    ]

    return {

        "total_vaccinations": int(
            latest["TOTAL_VACCINATIONS"].fillna(0).sum()
        ),

        "people_vaccinated": int(
            latest["PEOPLE_VACCINATED"].fillna(0).sum()
        ),

        "fully_vaccinated": int(
            latest["PEOPLE_FULLY_VACCINATED"].fillna(0).sum()
        ),

        "daily_vaccinations": int(
            latest["DAILY_VACCINATIONS"].fillna(0).sum()
        ),

        "countries": latest["COUNTRY"].nunique(),

        "latest_period": f"{latest_month_name} {latest_year}",

        "top_vaccinated_country": top_vaccinated_country,

        "top_fully_vaccinated_country": top_fully_vaccinated_country

    }


# ==========================================================
# VACCINATION CHART DATA
# ==========================================================

def get_total_vaccinations(limit=10):

    latest = get_latest_country_data()

    return (
        latest[
            ["COUNTRY", "TOTAL_VACCINATIONS"]
        ]
        .fillna(0)
        .sort_values(
            "TOTAL_VACCINATIONS",
            ascending=False
        )
        .head(limit)
    )


def get_people_vaccinated(limit=10):

    latest = get_latest_country_data()

    return (
        latest[
            ["COUNTRY", "PEOPLE_VACCINATED"]
        ]
        .fillna(0)
        .sort_values(
            "PEOPLE_VACCINATED",
            ascending=False
        )
        .head(limit)
    )


def get_fully_vaccinated(limit=10):

    latest = get_latest_country_data()

    return (
        latest[
            ["COUNTRY", "PEOPLE_FULLY_VACCINATED"]
        ]
        .fillna(0)
        .sort_values(
            "PEOPLE_FULLY_VACCINATED",
            ascending=False
        )
        .head(limit)
    )


def get_daily_vaccinations():

    monthly = (
        df.groupby(["YEAR", "MONTH"], as_index=False)
        ["DAILY_VACCINATIONS"]
        .sum()
        .sort_values(["YEAR", "MONTH"])
    )

    monthly["DATE"] = pd.to_datetime(
        monthly[["YEAR", "MONTH"]].assign(DAY=1)
    )

    return monthly


def get_vaccination_comparison():

    comparison = (
        df.groupby(["YEAR", "MONTH"], as_index=False)
        .agg(
            PEOPLE_VACCINATED=("PEOPLE_VACCINATED", "sum"),
            PEOPLE_FULLY_VACCINATED=("PEOPLE_FULLY_VACCINATED", "sum")
        )
        .sort_values(["YEAR", "MONTH"])
    )

    comparison["DATE"] = pd.to_datetime(
        comparison[["YEAR", "MONTH"]].assign(DAY=1)
    )

    return comparison

# =====================================================
# OVERVIEW PAGE
# =====================================================

def get_overview_kpis():
    """
    Returns KPI values for the Overview page.
    """

    latest = get_latest_country_data()
    mobility = get_latest_mobility_data()

    return {

        # -----------------------------
        # Cybersecurity KPIs
        # -----------------------------
        "total_incidents": latest["TOTAL_INCIDENTS"].sum(),

        "financial_loss": latest["TOTAL_FINANCIAL_LOSS_MILLION"].sum(),

        "affected_users": latest["TOTAL_AFFECTED_USERS"].sum(),

        "avg_resolution_time": round(
            latest["AVG_RESOLUTION_TIME_HOURS"].mean(),
            1
        ),

        # -----------------------------
        # COVID KPIs
        # -----------------------------
        "total_cases": latest["TOTAL_CONFIRMED"].sum(),

        # -----------------------------
        # Vaccination KPIs
        # -----------------------------
        "total_vaccinations": latest["TOTAL_VACCINATIONS"].sum(),

        # -----------------------------
        # Mobility KPIs
        # -----------------------------
        "avg_workplace_change": round(
            mobility["WORKPLACES_CHANGE_PERC"].mean(),
            1
        ),

        # -----------------------------
        # Dataset Coverage
        # -----------------------------
        "countries": latest["COUNTRY"].nunique(),

    }

# =====================================================
# OVERVIEW CHART DATA
# =====================================================

def get_overview_cyber_trend():

    monthly = (
        df.groupby(["YEAR", "MONTH"], as_index=False)
        ["TOTAL_INCIDENTS"]
        .sum()
        .sort_values(["YEAR", "MONTH"])
    )

    monthly["DATE"] = pd.to_datetime(
        monthly[["YEAR", "MONTH"]].assign(DAY=1)
    )

    return monthly


def get_overview_covid_trend():

    monthly = (
        df.groupby(["YEAR", "MONTH"], as_index=False)
        ["MONTHLY_NEW_CASES"]
        .sum()
        .sort_values(["YEAR", "MONTH"])
    )

    monthly["DATE"] = pd.to_datetime(
        monthly[["YEAR", "MONTH"]].assign(DAY=1)
    )

    return monthly


def get_overview_vaccination_trend():

    monthly = (
        df.groupby(["YEAR", "MONTH"], as_index=False)
        ["DAILY_VACCINATIONS"]
        .sum()
        .sort_values(["YEAR", "MONTH"])
    )

    monthly["DATE"] = pd.to_datetime(
        monthly[["YEAR", "MONTH"]].assign(DAY=1)
    )

    return monthly


def get_overview_workplace_trend():

    monthly = (
        df.dropna(subset=["WORKPLACES_CHANGE_PERC"])
        .groupby(["YEAR", "MONTH"], as_index=False)
        ["WORKPLACES_CHANGE_PERC"]
        .mean()
        .sort_values(["YEAR", "MONTH"])
    )

    monthly["DATE"] = pd.to_datetime(
        monthly[["YEAR", "MONTH"]].assign(DAY=1)
    )

    return monthly
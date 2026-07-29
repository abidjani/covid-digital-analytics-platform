from dashboard.utils.data_loader import get_latest_country_data

latest = get_latest_country_data()

print(
    latest[
        [
            "TOTAL_VACCINATIONS",
            "PEOPLE_VACCINATED",
            "PEOPLE_FULLY_VACCINATED",
            "DAILY_VACCINATIONS"
        ]
    ].describe()
)


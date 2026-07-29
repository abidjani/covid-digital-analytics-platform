import plotly.express as px

from dashboard.utils.chart_style import apply_chart_theme
from dashboard.components.graph import dashboard_graph

from dashboard.utils.data_loader import (
    get_total_vaccinations,
    get_people_vaccinated,
    get_fully_vaccinated,
    get_daily_vaccinations,
    get_vaccination_comparison
)


# ==========================================================
# TOTAL VACCINATIONS
# ==========================================================

def create_total_vaccinations_chart():

    df = get_total_vaccinations()

    fig = px.bar(
        df,
        x="COUNTRY",
        y="TOTAL_VACCINATIONS",
        title="Top Countries by Total Vaccinations"
    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)


# ==========================================================
# PEOPLE VACCINATED
# ==========================================================

def create_people_vaccinated_chart():

    df = get_people_vaccinated()

    fig = px.bar(
        df,
        x="COUNTRY",
        y="PEOPLE_VACCINATED",
        title="People Vaccinated"
    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)


# ==========================================================
# FULLY VACCINATED
# ==========================================================

def create_fully_vaccinated_chart():

    df = get_fully_vaccinated()

    fig = px.bar(
        df,
        x="COUNTRY",
        y="PEOPLE_FULLY_VACCINATED",
        title="Fully Vaccinated"
    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)


# ==========================================================
# DAILY VACCINATIONS
# ==========================================================

def create_daily_vaccinations_chart():

    df = get_daily_vaccinations()

    fig = px.line(
        df,
        x="DATE",
        y="DAILY_VACCINATIONS",
        title="Daily Vaccinations Over Time",
        markers=True
    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)


# ==========================================================
# VACCINATION COMPARISON
# ==========================================================

def create_vaccination_comparison_chart():

    df = get_vaccination_comparison()

    fig = px.line(
        df,
        x="DATE",
        y=[
            "PEOPLE_VACCINATED",
            "PEOPLE_FULLY_VACCINATED"
        ],
        title="People Vaccinated vs Fully Vaccinated",
        markers=True
    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)
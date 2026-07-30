from dash import html

from dashboard.components.page_header import page_header
from dashboard.components.section_title import section_title
from dashboard.components.kpi_card import kpi_card
from dashboard.components.chart_card import chart_card

from dashboard.utils.helpers import format_number
from dashboard.utils.data_loader import get_covid_kpis

from dashboard.charts.covid_charts import (
    create_monthly_cases_chart,
    create_monthly_deaths_chart,
    create_top_cases_chart,
    create_top_deaths_chart,
    create_cases_vs_deaths_chart,
    create_vaccination_progress_chart,
)


def layout():

    kpis = get_covid_kpis()

    return html.Div(

        [

            # ======================================================
            # HEADER
            # ======================================================

            page_header(
                "COVID-19 Analytics",
                "Global COVID-19 statistics and trends"
            ),

            # ======================================================
            # KPI SECTION
            # ======================================================

            # section_title("Key Performance Indicators"),

            html.Div(

                [

                    kpi_card(
                        "Confirmed Cases",
                        format_number(kpis["confirmed"])
                    ),

                    kpi_card(
                        "Deaths",
                        format_number(kpis["deaths"])
                    ),

                    kpi_card(
                        "Monthly Cases",
                        format_number(kpis["monthly_cases"])
                    ),

                    kpi_card(
                        "Monthly Deaths",
                        format_number(kpis["monthly_deaths"])
                    ),

                    kpi_card(
                        "Countries",
                        format_number(kpis["countries"])
                    ),

                    kpi_card(
                        "Latest Period",
                        kpis["latest_period"]
                    ),

                    kpi_card(
                        "Highest Cases",
                        kpis["top_cases_country"]
                    ),

                    kpi_card(
                        "Highest Deaths",
                        kpis["top_deaths_country"]
                    ),

                ],

                className="kpi-grid"

            ),

            # ======================================================
            # MONTHLY CASES (FULL WIDTH)
            # ======================================================

            # section_title("COVID Trends"),

            chart_card(
                "Monthly New Cases",
                create_monthly_cases_chart()
            ),

            # ======================================================
            # ROW 2
            # ======================================================

            html.Div(

                [

                    chart_card(
                        "Monthly New Deaths",
                        create_monthly_deaths_chart()
                    ),

                    chart_card(
                        "Top 10 Countries by Cases",
                        create_top_cases_chart()
                    ),

                ],

                className="chart-grid"

            ),

            # ======================================================
            # ROW 3
            # ======================================================

            html.Div(

                [

                    chart_card(
                        "Top 10 Countries by Deaths",
                        create_top_deaths_chart()
                    ),

                    chart_card(
                        "Cases vs Deaths",
                        create_cases_vs_deaths_chart()
                    ),

                ],

                className="chart-grid"

            ),

            # ======================================================
            # LAST CHART (FULL WIDTH)
            # ======================================================

            chart_card(
                "Vaccination Progress",
                create_vaccination_progress_chart()
            ),

        ],

        className="page-container"

    )
from dash import html

from dashboard.components.page_header import page_header
from dashboard.components.section_title import section_title
from dashboard.components.kpi_card import kpi_card
from dashboard.components.chart_card import chart_card

from dashboard.utils.helpers import format_number
from dashboard.utils.data_loader import get_vaccination_kpis

from dashboard.charts.vaccination_charts import (
    create_total_vaccinations_chart,
    create_people_vaccinated_chart,
    create_fully_vaccinated_chart,
    create_daily_vaccinations_chart,
    create_vaccination_comparison_chart,
)


def layout():

    kpis = get_vaccination_kpis()

    return html.Div(

        [

            # ======================================================
            # HEADER
            # ======================================================

            page_header(
                "Vaccination Analytics",
                "Global COVID-19 vaccination statistics and trends"
            ),

            # ======================================================
            # KPI SECTION
            # ======================================================

            section_title("Key Performance Indicators"),

            html.Div(

                [

                    kpi_card(
                        "Total Vaccinations",
                        format_number(kpis["total_vaccinations"])
                    ),

                    kpi_card(
                        "People Vaccinated",
                        format_number(kpis["people_vaccinated"])
                    ),

                    kpi_card(
                        "Fully Vaccinated",
                        format_number(kpis["fully_vaccinated"])
                    ),

                    kpi_card(
                        "Daily Vaccinations",
                        format_number(kpis["daily_vaccinations"])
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
                        "Highest Vaccinated",
                        kpis["top_vaccinated_country"]
                    ),

                    kpi_card(
                        "Highest Fully Vaccinated",
                        kpis["top_fully_vaccinated_country"]
                    ),

                ],

                className="kpi-grid"

            ),

            # ======================================================
            # MAIN CHART
            # ======================================================

            section_title("Vaccination Trends"),

            chart_card(
                "Daily Vaccinations",
                create_daily_vaccinations_chart()
            ),

            # ======================================================
            # ROW 2
            # ======================================================

            html.Div(

                [

                    chart_card(
                        "Top Countries by Total Vaccinations",
                        create_total_vaccinations_chart()
                    ),

                    chart_card(
                        "Top Countries by People Vaccinated",
                        create_people_vaccinated_chart()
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
                        "Top Countries by Fully Vaccinated",
                        create_fully_vaccinated_chart()
                    ),

                    chart_card(
                        "Vaccinated vs Fully Vaccinated",
                        create_vaccination_comparison_chart()
                    ),

                ],

                className="chart-grid"

            ),

        ],

        className="page-container"

    )
from dash import html

from dashboard.components.page_header import page_header
from dashboard.components.section_title import section_title
from dashboard.components.kpi_card import kpi_card
from dashboard.components.chart_card import chart_card

from dashboard.utils.helpers import format_number
from dashboard.utils.data_loader import get_overview_kpis

from dashboard.charts.overview_charts import (
    create_cyber_trend_chart,
    create_top_incidents_chart,
    create_financial_loss_chart,
    create_covid_cases_chart,
    create_vaccination_chart,
    create_workplace_chart,
)


def layout():

    kpis = get_overview_kpis()

    return html.Div(

        [

            # ======================================================
            # HEADER
            # ======================================================

            page_header(
                "Overview Dashboard",
                "Executive summary of COVID-19, Vaccination, Mobility and Cybersecurity"
            ),

            # ======================================================
            # KPI SECTION
            # ======================================================

            # section_title("Key Performance Indicators"),

            html.Div(

                [

                    kpi_card(
                        "Total Incidents",
                        format_number(kpis["total_incidents"])
                    ),

                    kpi_card(
                        "Financial Loss ($M)",
                        format_number(kpis["financial_loss"])
                    ),

                    kpi_card(
                        "Affected Users",
                        format_number(kpis["affected_users"])
                    ),

                    kpi_card(
                        "Avg Resolution (hrs)",
                        kpis["avg_resolution_time"]
                    ),

                    kpi_card(
                        "COVID Cases",
                        format_number(kpis["total_cases"])
                    ),

                    kpi_card(
                        "Vaccinations",
                        format_number(kpis["total_vaccinations"])
                    ),

                    kpi_card(
                        "Avg Workplace Change",
                        f"{kpis['avg_workplace_change']}%"
                    ),

                    kpi_card(
                        "Countries",
                        format_number(kpis["countries"])
                    ),

                ],

                className="kpi-grid"

            ),

            # ======================================================
            # CYBERSECURITY TREND (FULL WIDTH)
            # ======================================================

            section_title("Cybersecurity Overview"),

            chart_card(
                "Cybersecurity Trend",
                create_cyber_trend_chart()
            ),

            # ======================================================
            # ROW 2
            # ======================================================

            html.Div(

                [

                    chart_card(
                        "Top Countries by Incidents",
                        create_top_incidents_chart()
                    ),

                    chart_card(
                        "Financial Loss by Country",
                        create_financial_loss_chart()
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
                        "COVID Cases Trend",
                        create_covid_cases_chart()
                    ),

                    chart_card(
                        "Vaccination Trend",
                        create_vaccination_chart()
                    ),

                ],

                className="chart-grid"

            ),

            # ======================================================
            # LAST CHART (FULL WIDTH)
            # ======================================================

            chart_card(
                "Workplace Mobility Trend",
                create_workplace_chart()
            ),

        ],

        className="page-container"

    )
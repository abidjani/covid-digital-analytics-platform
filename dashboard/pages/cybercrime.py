from dash import html

from dashboard.components.page_header import page_header
from dashboard.components.section_title import section_title
from dashboard.components.kpi_card import kpi_card
from dashboard.components.chart_card import chart_card

from dashboard.utils.helpers import format_number
from dashboard.utils.data_loader import get_cybercrime_kpis

from dashboard.charts.cybercrime_charts import (
    create_monthly_incidents_chart,
    create_top_incidents_chart,
    create_financial_loss_chart,
    create_affected_users_chart,
    create_resolution_time_chart,
)


def layout():

    kpis = get_cybercrime_kpis()

    return html.Div(

        [

            # ======================================================
            # HEADER
            # ======================================================

            page_header(
                "Cybercrime Analytics",
                "Global cybersecurity incidents and trends"
            ),

            # ======================================================
            # KPI SECTION
            # ======================================================

            section_title("Key Performance Indicators"),

            html.Div(

                [

                    kpi_card(
                        "Total Incidents",
                        format_number(kpis["incidents"])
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
                        str(kpis["avg_resolution"])
                    ),

                ],

                className="kpi-grid"

            ),

            # ======================================================
            # MONTHLY INCIDENTS
            # ======================================================

            section_title("Cybercrime Trends"),

            chart_card(
                "Monthly Cybercrime Incidents",
                create_monthly_incidents_chart()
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
                        "Affected Users",
                        create_affected_users_chart()
                    ),

                    chart_card(
                        "Average Resolution Time",
                        create_resolution_time_chart()
                    ),

                ],

                className="chart-grid"

            ),

        ],

        className="page-container"

    )
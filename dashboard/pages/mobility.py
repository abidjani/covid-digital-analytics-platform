from dash import html

from dashboard.components.page_header import page_header
from dashboard.components.section_title import section_title
from dashboard.components.kpi_card import kpi_card
from dashboard.components.chart_card import chart_card

from dashboard.utils.helpers import format_number
from dashboard.utils.data_loader import get_mobility_kpis

from dashboard.charts.mobility_charts import (
    create_workplace_mobility_chart,
    create_residential_mobility_chart,
    create_retail_mobility_chart,
    create_parks_mobility_chart,
    create_mobility_comparison_chart,
)


def layout():

    kpis = get_mobility_kpis()

    return html.Div(

        [

            # ======================================================
            # HEADER
            # ======================================================

            page_header(
                "Mobility Analytics",
                "Google Community Mobility Trends during COVID-19"
            ),

            # ======================================================
            # KPI SECTION
            # ======================================================

            section_title("Key Performance Indicators"),

            html.Div(

                [

                    kpi_card(
                        "Workplace Change %",
                        str(kpis["workplace"])
                    ),

                    kpi_card(
                        "Residential Change %",
                        str(kpis["residential"])
                    ),

                    kpi_card(
                        "Retail Change %",
                        str(kpis["retail"])
                    ),

                    kpi_card(
                        "Parks Change %",
                        str(kpis["parks"])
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
                        "Highest Workplace",
                        kpis["top_workplace"]
                    ),

                    kpi_card(
                        "Highest Residential",
                        kpis["top_residential"]
                    ),

                ],

                className="kpi-grid"

            ),

            # ======================================================
            # MAIN CHART
            # ======================================================

            section_title("Mobility Trends"),

            chart_card(
                "Workplace Mobility Trend",
                create_workplace_mobility_chart()
            ),

            # ======================================================
            # ROW 2
            # ======================================================

            html.Div(

                [

                    chart_card(
                        "Residential Mobility",
                        create_residential_mobility_chart()
                    ),

                    chart_card(
                        "Retail & Recreation Mobility",
                        create_retail_mobility_chart()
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
                        "Parks Mobility",
                        create_parks_mobility_chart()
                    ),

                    chart_card(
                        "Workplace vs Residential",
                        create_mobility_comparison_chart()
                    ),

                ],

                className="chart-grid"

            ),

        ],

        className="page-container"

    )
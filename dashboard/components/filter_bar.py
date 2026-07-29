from dash import html, dcc

from dashboard.utils.constants import *


def filter_bar(
    countries=None,
    years=None,
    months=None
):

    countries = countries or []
    years = years or []
    months = months or []

    return html.Div(

        [

            dcc.Dropdown(

                id="country-filter",

                options=[
                    {
                        "label": country,
                        "value": country
                    }
                    for country in countries
                ],

                placeholder="Select Country",

                clearable=True

            ),

            dcc.Dropdown(

                id="year-filter",

                options=[
                    {
                        "label": year,
                        "value": year
                    }
                    for year in years
                ],

                placeholder="Select Year",

                clearable=True

            ),

            dcc.Dropdown(

                id="month-filter",

                options=[
                    {
                        "label": month,
                        "value": month
                    }
                    for month in months
                ],

                placeholder="Select Month",

                clearable=True

            )

        ],

        style={

            "display": "grid",

            "gridTemplateColumns": "repeat(3, 1fr)",

            "gap": GRID_GAP,

            "marginBottom": "30px"

        }

    )
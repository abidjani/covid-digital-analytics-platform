from dash import html

from dashboard.utils.constants import *


def chart_card(title, graph):

    return html.Div(

        [

            html.H3(

                title,

                style={

                    "color": TEXT_COLOR,

                    "fontFamily": FONT_FAMILY,

                    "fontSize": CARD_TITLE_SIZE,

                    "fontWeight": "600",

                    "margin": "0 0 20px 0"

                }

            ),

            graph

        ],

        style={

            "backgroundColor": CARD_COLOR,

            "border": CARD_BORDER,

            "borderRadius": CARD_RADIUS,

            "padding": CARD_PADDING,

            "height": "100%",

            "display": "flex",

            "flexDirection": "column",

            "boxSizing": "border-box"

        }

    )
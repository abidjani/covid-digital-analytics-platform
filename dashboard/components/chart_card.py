from dash import html, dcc

from dashboard.utils.constants import *


def chart_card(title, graph, chart_name=None):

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

            graph,

            html.Div(

                html.Button(

                    "💬 Add Comment",

                    id={
                        "type": "comment-button",
                        "chart": chart_name or title
                    },
                    className="comment-button",

                    n_clicks=0,

                    style={
                    "padding": "8px 16px",
                    "borderRadius": "6px",
                    "cursor": "pointer",
                    "border": "1px solid #A6E22E",
                    "backgroundColor": "transparent",
                    "color": "#637A36",
                    "fontWeight": "500"
                }

                ),

                style={

                    "display": "flex",

                    "justifyContent": "flex-end",

                    "marginTop": "15px"

                }

            )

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
from dash import html

from dashboard.utils.constants import *


def section_title(title, subtitle=None):

    children = [

        html.H2(

            title,

            style={

                "color": TEXT_COLOR,

                "fontFamily": FONT_FAMILY,

                "fontSize": SECTION_TITLE_SIZE,

                "fontWeight": "500",

                "margin": "0"

            }

        )

    ]

    if subtitle:

        children.append(

            html.P(

                subtitle,

                style={

                    "color": SUBTEXT_COLOR,

                    "fontFamily": FONT_FAMILY,

                    "fontSize": "8px",

                    "marginTop": "3px",

                    "marginBottom": "0"

                }

            )

        )

    return html.Div(

        children,

        style={

            "marginTop": "10",

            "marginBottom": "10"

        }

    )
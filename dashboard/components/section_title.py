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

                "fontWeight": "600",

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

                    "fontSize": "14px",

                    "marginTop": "6px",

                    "marginBottom": "0"

                }

            )

        )

    return html.Div(

        children,

        style={

            "marginTop": "20px",

            "marginBottom": "20px"

        }

    )
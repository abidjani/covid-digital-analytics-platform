from dash import html


def page_header(title, subtitle):

    return html.Div(

        style={
            "marginBottom": "35px"
        },

        children=[

            html.H1(
                title,
                style={
                    "margin": "0",
                    "fontSize": "34px",
                    "fontWeight": "700"
                }
            ),

            html.P(
                subtitle,
                style={
                    "marginTop": "8px",
                    "color": "#A8A8B3",
                    "fontSize": "15px"
                }
            )

        ]
    )
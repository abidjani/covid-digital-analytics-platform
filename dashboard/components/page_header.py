from dash import html


def page_header(title, subtitle):

    return html.Div(

        style={
            "marginBottom": "0"
        },

        children=[

            html.H1(
                title,
                style={
                    "margin": "0",
                    "fontSize": "18px",
                    "fontWeight": "600"
                }
            ),

            html.P(
                subtitle,
                style={
                    "marginTop": "0",
                    "color": "#A8A8B3",
                    "fontSize": "15px"
                }
            )

        ]
    )
from dash import html
from dashboard.components.sidebar import sidebar
from dashboard.pages.overview import layout as overview

layout = html.Div(

    style={
        "display": "flex",
        "width": "100vw",
        "height": "100vh",
        "backgroundColor": "#151518",
        "color": "white",
        "fontFamily": "Poppins, sans-serif"
    },

    children=[

        sidebar,

        html.Div(

            style={
                "flex": "1",
                "padding": "10px"
            },

            children=[
                overview
                
            ]

        )

    ]
)
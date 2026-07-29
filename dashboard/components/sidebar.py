from dash import html, dcc


MENU_ITEMS = [
    ("Overview", "/"),
    ("COVID-19", "/covid"),
    ("Cybercrime", "/cybercrime"),
    ("Vaccinations", "/vaccination"),
    ("Mobility", "/mobility"),
]


def create_sidebar(current_path):

    links = []

    for title, href in MENU_ITEMS:

        class_name = "sidebar-link"

        if current_path == href:
            class_name += " active"

        links.append(
            dcc.Link(
                title,
                href=href,
                className=class_name
            )
        )

    return html.Div(

        style={
            "width": "250px",
            "backgroundColor": "#1A1A1D",
            "padding": "40px 30px",
            "boxSizing": "border-box",
            "borderRight": "1px solid #2C2C30"
        },

        children=[

            html.H2(
                "CDAP",
                style={
                    "fontWeight": "700",
                    "color": "#A6E500",
                    "marginBottom": "5px"
                }
            ),

            html.P(
                "COVID Digital Analytics Platform",
                style={
                    "fontSize": "14px",
                    "color": "#A8A8B3",
                    "marginBottom": "30px"
                }
            ),

            html.Div(
                style={
                    "height": "1px",
                    "backgroundColor": "#2C2C30",
                    "marginBottom": "30px"
                }
            ),

            html.Div(links)

        ]
    )
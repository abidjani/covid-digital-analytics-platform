from dash import Dash, html, dcc, Input, Output
from dashboard.components.sidebar import create_sidebar

from dashboard.pages import (
    overview,
    covid,
    vaccination,
    mobility,
    cybercrime,
   
)

app = Dash(
    __name__,
    suppress_callback_exceptions=True,
)

app.title = "COVID Digital Analytics Platform"


@app.callback(
    Output("app-layout", "children"),
    Input("url", "pathname"),
)
def render_app(pathname):

    routes = {
        "/": overview.layout,
        "/overview": overview.layout,
        "/covid": covid.layout,
        "/vaccination": vaccination.layout,
        "/mobility": mobility.layout,
        "/cybercrime": cybercrime.layout
        
    }

    page = routes.get(pathname, overview.layout)

    return [

        create_sidebar(pathname),

        html.Div(
            page(),
            className="main-content",
        )

    ]


app.layout = html.Div(

    [

        dcc.Location(id="url"),

        html.Div(
            id="app-layout",
            style={
                "display": "flex",
                "minHeight": "100vh",
            },
        ),

    ]

)


if __name__ == "__main__":
    app.run(debug=True)
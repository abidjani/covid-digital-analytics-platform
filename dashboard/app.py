from dash import Dash, html, dcc, Input, Output
from dashboard.components.sidebar import create_sidebar
import dashboard.callbacks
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
        "/cybercrime": cybercrime.layout,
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

        dcc.Store(id="selected-chart"),

        html.Div(
            id="comment-modal",
            style={
                "display": "none",
                "position": "fixed",
                "top": 0,
                "left": 0,
                "width": "100%",
                "height": "100%",
                "backgroundColor": "rgba(0,0,0,0.6)",
                "justifyContent": "center",
                "alignItems": "center",
                "zIndex": "9999",
            },
            children=[
                html.Div(
                    [

                        html.H3(
                            "Add Comment",
                            style={
                                "color": "white",
                                "textAlign": "center",
                                "marginBottom": "20px",
                            },
                        ),

                        dcc.Input(
                            id="comment-name",
                            type="text",
                            placeholder="Your name",
                            style={
                                "width": "100%",
                                "padding": "10px",
                                "marginBottom": "15px",
                                "backgroundColor": "#FFFFFF",
                                "color": "#000000",
                                "border": "1px solid #CCCCCC",
                                "borderRadius": "5px",
                                "fontSize": "14px",
                            },
                        ),

                        dcc.Textarea(
                            id="comment-text",
                            placeholder="Write your comment...",
                            style={
                                "width": "100%",
                                "height": "120px",
                                "padding": "10px",
                                "marginBottom": "15px",
                                "backgroundColor": "#FFFFFF",
                                "color": "#000000",
                                "border": "1px solid #CCCCCC",
                                "borderRadius": "5px",
                                "resize": "none",
                                "fontSize": "14px",
                            },
                        ),

                        html.Div(
                            id="comment-message",
                            style={
                                "textAlign": "center",
                                "marginBottom": "15px",
                                "fontWeight": "bold",
                                "color": "#A6E500",
                            },
                        ),

                        html.Div(
                            [
                                html.Button(
                                    "Save",
                                    id="save-comment",
                                    className="comment-button",
                                ),

                                html.Button(
                                    "Close",
                                    id="close-comment",
                                    className="comment-button",
                                    style={
                                        "marginLeft": "10px",
                                    },
                                ),
                            ],
                            style={
                                "display": "flex",
                                "justifyContent": "center",
                            },
                        ),

                    ],
                    style={
                        "backgroundColor": "#1E1E1E",
                        "padding": "25px",
                        "borderRadius": "10px",
                        "width": "450px",
                        "boxShadow": "0 8px 20px rgba(0,0,0,0.4)",
                    },
                )
            ],
        ),

    ]

)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8050,
        debug=True,
    )
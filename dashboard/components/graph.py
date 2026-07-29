from dash import dcc


def dashboard_graph(fig):

    return dcc.Graph(

        figure=fig,

        responsive=True,

        config={

            "displayModeBar": False,

            "responsive": True,

            "scrollZoom": False,

            "doubleClick": "reset",

            "displaylogo": False

        },

        style={

            "height": "100%",

            "width": "100%"

        }

    )
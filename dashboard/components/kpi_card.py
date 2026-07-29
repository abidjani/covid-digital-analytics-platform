from dash import html


def kpi_card(title, value, change=None):

    children = [

       

        html.P(
            title,
            style={
                "color": "#A8A8B3",
                "fontSize": "14px",
                "margin": "0"
            }
        ),

        html.H2(
            value,
            style={
                "marginTop": "12px",
                "marginBottom": "0",
                "fontSize": "22px",
                "fontWeight": "700",
                "color": "#FFFFFF"
            }
        )

        
    ]

    if change:

        children.append(

            html.P(
                change,
                style={
                    "marginTop": "12px",
                    "color": "#A6E500",
                    "fontSize": "13px"
                }
            )

        )

    return html.Div(

        children=children,

        style={
    "backgroundColor": "#1A1A1D",
    "border": "1px solid #2C2C30",
    "borderRadius": "14px",
    "padding": "22px",
    "width": "100%",
    "boxSizing": "border-box",
    "transition": "0.2s ease"
}
    )

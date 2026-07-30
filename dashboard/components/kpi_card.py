from dash import html


def kpi_card(title, value, change=None):

    children = [

       

        html.P(
            title,
            style={
                "color": "#A8A8B3",
                "fontSize": "15px",
                "margin": "0"
            }
        ),

        html.H2(
            value,
            style={
                "marginTop": "6px",
                "marginBottom": "0",
                "fontSize": "16px",
                "fontWeight": "600",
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
    "border": "1px solid rgba(166,226,46,0.18)",
    "borderRadius": "14px",
    "padding": "16px 18px",
    "width": "100%",
    "boxSizing": "border-box",
    "transition": "all 0.25s ease",
    "boxShadow": "0 0 8px rgba(166,226,46,0.05)"
}
    )

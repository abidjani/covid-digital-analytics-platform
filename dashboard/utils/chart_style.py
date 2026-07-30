import plotly.graph_objects as go
from dashboard.utils.constants import *

# ===========================
# Dashboard Colors
# ===========================

PRIMARY_GREEN = "#A6E22E"
SECONDARY_GREEN = "#7CB342"

GRID = "rgba(166,226,46,0.10)"
HOVER_BG = "#1A1D20"

def apply_chart_theme(fig: go.Figure):

    fig.update_layout(

        height=CHART_HEIGHT,

        paper_bgcolor=CARD_COLOR,
        plot_bgcolor=CARD_COLOR,

        font=dict(
            family=FONT_FAMILY,
            color=TEXT_COLOR,
            size=13
        ),

        # Reduced spacing
        margin=dict(
            l=12,
            r=12,
            t=12,
            b=12
        ),

        hovermode="x unified",

        hoverlabel=dict(
            bgcolor=HOVER_BG,
            bordercolor=PRIMARY_GREEN,
            font_size=13,
            font_family=FONT_FAMILY,
            font_color="white"
        ),

        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.01,
            xanchor="right",
            x=1,
            bgcolor="rgba(0,0,0,0)",
            font=dict(
                size=LEGEND_FONT_SIZE,
                color=TEXT_COLOR
            )
        ),

        xaxis=dict(
            showgrid=False,
            showline=False,
            zeroline=False,
            ticks="outside",
            ticklen=4,
            tickcolor="rgba(166,226,46,0.20)",
            tickfont=dict(
                size=AXIS_FONT_SIZE,
                color=SUBTEXT_COLOR
            )
        ),

        yaxis=dict(
            showgrid=True,
            gridcolor=GRID,
            gridwidth=1,
            griddash="dot",
            zeroline=False,
            showline=False,
            ticks="outside",
            ticklen=4,
            tickcolor="rgba(166,226,46,0.20)",
            tickfont=dict(
                size=AXIS_FONT_SIZE,
                color=SUBTEXT_COLOR
            ),
            tickformat="~s"
        ),

        colorway=[
            PRIMARY_GREEN,
            "#4FC3F7",
            "#FFB74D",
            "#EF5350",
            "#AB47BC",
            "#26A69A"
        ]
    )

    # ----------------------------
    # Line Charts
    # ----------------------------
    # fig.update_traces(
    #     selector=dict(type="scatter"),
    #     line=dict(
    #         width=3,
    #         color=PRIMARY_GREEN
    #     ),
    #     marker=dict(
    #         size=7,
    #         color=PRIMARY_GREEN,
    #         line=dict(
    #             color="white",
    #             width=1
    #         )
    #     )
    # )

    # ----------------------------
    # Bar Charts
    # ----------------------------
    fig.update_traces(
    selector=dict(type="bar"),
    marker_line_width=0
    )

    return fig
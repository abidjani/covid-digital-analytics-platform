import plotly.graph_objects as go

from dashboard.utils.constants import *


# Dashboard Accent Colors
PRIMARY_GREEN = "#A6E22E"      # Main dashboard green
SECONDARY_GREEN = "#7CB342"
GRID = "rgba(255,255,255,0.08)"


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

        margin=dict(
            l=20,
            r=20,
            t=20,
            b=20
        ),

        hovermode="x unified",

        hoverlabel=dict(
            bgcolor="#232428",
            bordercolor=PRIMARY_GREEN,
            font_size=12,
            font_family=FONT_FAMILY,
            font_color="white"
        ),

        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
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
            tickfont=dict(
                size=AXIS_FONT_SIZE,
                color=SUBTEXT_COLOR
            )
        ),

        yaxis=dict(
            showgrid=True,
            gridcolor=GRID,
            gridwidth=1,
            zeroline=False,
            showline=False,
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

    # ------------------------------
    # Line charts
    # ------------------------------
    fig.update_traces(
        selector=dict(type="scatter"),
        line=dict(
            width=3,
            color=PRIMARY_GREEN
        ),
        marker=dict(
            size=6,
            color=PRIMARY_GREEN,
            line=dict(
                width=1,
                color="white"
            )
        )
    )

    # ------------------------------
    # Bar charts
    # ------------------------------
    fig.update_traces(
        selector=dict(type="bar"),
        marker=dict(
            color=PRIMARY_GREEN,
            line=dict(
                width=0
            )
        )
    )

    return fig
import plotly.express as px

from dashboard.components.graph import dashboard_graph
from dashboard.utils.chart_style import apply_chart_theme

from dashboard.utils.data_loader import (
    get_monthly_incidents,
    get_top_incidents,
    get_financial_loss,
    get_affected_users,
    get_resolution_time
)

import plotly.graph_objects as go

# ==========================================================
# MONTHLY INCIDENTS
# ==========================================================

def create_monthly_incidents_chart():

    df = get_monthly_incidents()

    fig = go.Figure()

    # ----------------------------------------------------------
    # Columns
    # ----------------------------------------------------------
    fig.add_trace(
        go.Bar(
            x=df["DATE"],
            y=df["TOTAL_INCIDENTS"],
            name="Monthly Incidents",
            marker=dict(
                color="rgba(80,180,255,0.45)",
                line=dict(
                    color="rgba(80,180,255,0.9)",
                    width=1
                )
            ),
            hovertemplate=
            "<b>%{x|%b %Y}</b><br>"
            "Incidents: %{y:,}<extra></extra>",
        )
    )

    # ----------------------------------------------------------
    # Trend Line
    # ----------------------------------------------------------
    fig.add_trace(
        go.Scatter(
            x=df["DATE"],
            y=df["TOTAL_INCIDENTS"],
            mode="lines+markers",
            name="Trend",
            line=dict(
                color="#A6E500",
                width=4,
                shape="spline"
            ),
            marker=dict(
                size=9,
                color="#A6E500",
                line=dict(
                    color="white",
                    width=2
                )
            ),
        )
    )

    # ----------------------------------------------------------
    # Peak Annotation
    # ----------------------------------------------------------
    peak = df.loc[df["TOTAL_INCIDENTS"].idxmax()]

    fig.add_annotation(
        x=peak["DATE"],
        y=peak["TOTAL_INCIDENTS"],
        text=f"<b>Peak<br>{peak['TOTAL_INCIDENTS']}</b>",
        showarrow=True,
        arrowhead=2,
        bgcolor="#0f2233",
        bordercolor="#53b8ff",
        borderwidth=1,
        font=dict(color="white", size=11),
        yshift=25
    )

    fig.update_layout(

        title=None,
        xaxis_title=None,
        yaxis_title="Incidents",

        barmode="overlay",

        legend=dict(
            orientation="h",
            y=1.05,
            x=1,
            xanchor="right"
        ),

        hovermode="x unified"
    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)
# ==========================================================
# TOP INCIDENTS
# ==========================================================

def create_top_incidents_chart():

    df = get_top_incidents().sort_values(
        "TOTAL_INCIDENTS",
        ascending=True
    )

    colors = [
        "rgba(166,229,0,0.35)",
        "rgba(166,229,0,0.45)",
        "rgba(166,229,0,0.55)",
        "rgba(166,229,0,0.65)",
        "#A6E500"
    ]

    # Repeat colors if more than 5 countries
    bar_colors = (colors * ((len(df) // len(colors)) + 1))[-len(df):]

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=df["TOTAL_INCIDENTS"],
            y=df["COUNTRY"],
            orientation="h",

            marker=dict(
                color=bar_colors,
                line=dict(
                    color="#A6E500",
                    width=1
                )
            ),

            text=df["TOTAL_INCIDENTS"],
            textposition="outside",

            hovertemplate=
            "<b>%{y}</b><br>"
            "Incidents: <b>%{x:,}</b>"
            "<extra></extra>",

            showlegend=False
        )
    )

    fig.update_layout(

        title=None,

        xaxis_title="Incidents",
        yaxis_title=None,

        margin=dict(
            t=20,
            l=20,
            r=40,
            b=20
        ),

        bargap=0.35,

        xaxis=dict(
            showgrid=True,
            gridcolor="rgba(255,255,255,0.08)",
            zeroline=False
        ),

        yaxis=dict(
            showgrid=False,
            categoryorder="total ascending"
        )

    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)

# ==========================================================
# FINANCIAL LOSS
# ==========================================================

def create_financial_loss_chart():

    df = get_financial_loss().sort_values(
        "TOTAL_FINANCIAL_LOSS_MILLION",
        ascending=False
    )

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=df["COUNTRY"],
            y=df["TOTAL_FINANCIAL_LOSS_MILLION"],

            marker=dict(
                color="#A6E500",
                line=dict(
                    color="#D8FF73",
                    width=1.5
                )
            ),

            text=[f"${v:,.0f}M" for v in df["TOTAL_FINANCIAL_LOSS_MILLION"]],
            textposition="outside",

            hovertemplate=
            "<b>%{x}</b><br>"
            "Financial Loss: <b>$%{y:,.1f} Million</b>"
            "<extra></extra>",

            showlegend=False
        )
    )

    fig.update_layout(

        title=None,

        xaxis_title=None,
        yaxis_title="Loss (Million USD)",

        margin=dict(
            t=25,
            l=20,
            r=20,
            b=20
        ),

        bargap=0.35,

        xaxis=dict(
            showgrid=False,
            tickangle=-25
        ),

        yaxis=dict(
            showgrid=True,
            gridcolor="rgba(255,255,255,0.08)",
            zeroline=False
        )

    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)

# ==========================================================
# AFFECTED USERS
# ==========================================================

def create_affected_users_chart():

    df = get_affected_users().sort_values(
        "TOTAL_AFFECTED_USERS",
        ascending=False
    ).reset_index(drop=True)

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df["COUNTRY"],
            y=df["TOTAL_AFFECTED_USERS"],

            mode="markers+text",

            text=[f"{v:,.0f}" for v in df["TOTAL_AFFECTED_USERS"]],
            textposition="top center",

            marker=dict(
                size=df["TOTAL_AFFECTED_USERS"] / df["TOTAL_AFFECTED_USERS"].max() * 55 + 12,
                color="#A6E500",
                opacity=0.75,
                line=dict(
                    color="white",
                    width=2
                )
            ),

            hovertemplate=
            "<b>%{x}</b><br>"
            "Affected Users: <b>%{y:,.0f}</b>"
            "<extra></extra>",

            showlegend=False
        )
    )

    fig.update_layout(

        title=None,

        xaxis_title=None,
        yaxis_title="Affected Users",

        margin=dict(
            t=25,
            l=20,
            r=20,
            b=20
        ),

        xaxis=dict(
            showgrid=False,
            tickangle=-25
        ),

        yaxis=dict(
            showgrid=True,
            gridcolor="rgba(255,255,255,0.08)",
            zeroline=False
        )

    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)
import plotly.graph_objects as go

# ==========================================================
# RESOLUTION TIME
# ==========================================================

def create_resolution_time_chart():

    df = get_resolution_time().sort_values(
        "AVG_RESOLUTION_TIME_HOURS",
        ascending=True
    )

    fig = go.Figure()

    # ---------------------------------------------------------
    # Lollipop stems
    # ---------------------------------------------------------
    for _, row in df.iterrows():

        fig.add_trace(
            go.Scatter(
                x=[0, row["AVG_RESOLUTION_TIME_HOURS"]],
                y=[row["COUNTRY"], row["COUNTRY"]],
                mode="lines",
                line=dict(
                    color="rgba(166,229,0,0.35)",
                    width=3
                ),
                hoverinfo="skip",
                showlegend=False
            )
        )

    # ---------------------------------------------------------
    # Lollipop heads
    # ---------------------------------------------------------
    fig.add_trace(
        go.Scatter(
            x=df["AVG_RESOLUTION_TIME_HOURS"],
            y=df["COUNTRY"],

            mode="markers+text",

            text=[f"{v:.1f} h" for v in df["AVG_RESOLUTION_TIME_HOURS"]],
            textposition="middle right",

            marker=dict(
                size=16,
                color="#A6E500",
                line=dict(
                    color="white",
                    width=2
                )
            ),

            hovertemplate=
            "<b>%{y}</b><br>"
            "Average Resolution Time: <b>%{x:.1f} hours</b>"
            "<extra></extra>",

            showlegend=False
        )
    )

    fig.update_layout(

        title=None,

        xaxis_title="Hours",
        yaxis_title=None,

        margin=dict(
            t=20,
            l=20,
            r=40,
            b=20
        ),

        xaxis=dict(
            showgrid=True,
            gridcolor="rgba(255,255,255,0.08)",
            zeroline=False
        ),

        yaxis=dict(
            showgrid=False
        )

    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)
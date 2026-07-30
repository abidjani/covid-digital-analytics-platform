from dashboard.components.graph import dashboard_graph
from dashboard.utils.chart_style import apply_chart_theme
import plotly.graph_objects as go

import plotly.express as px

from dashboard.utils.data_loader import (
    get_monthly_incidents,
    get_top_incidents,
    get_financial_loss,
    get_monthly_cases,
    get_daily_vaccinations,
    get_workplace_mobility,
)


# ==========================================================
# COMMON STYLE
# ==========================================================

def style_chart(fig, height=380):

    apply_chart_theme(fig)

    fig.update_layout(

        title=None,

        height=height,

        hovermode="x unified",

        margin=dict(
            l=20,
            r=20,
            t=20,
            b=20
        ),

        legend_title=None,

        font=dict(size=13),

        xaxis=dict(
            showgrid=False,
            zeroline=False
        ),

        yaxis=dict(
            gridcolor="rgba(255,255,255,0.08)",
            zeroline=False,
            tickformat="~s"
        )

    )

    return fig


# ==========================================================
# CYBER INCIDENTS TREND
# ==========================================================
def create_cyber_trend_chart():

    data = get_monthly_incidents()

    fig = go.Figure()

    # ======================================
    # Monthly Incidents (Blue Bars)
    # ======================================
    fig.add_bar(
        x=data["DATE"],
        y=data["TOTAL_INCIDENTS"],
        name="Monthly Incidents",
        marker=dict(
            color="rgba(79,195,247,0.45)",
            line=dict(
                color="#4FC3F7",
                width=1.2
            )
        ),
        hovertemplate="<b>%{x|%b %Y}</b><br><b>%{y:,.0f}</b> Incidents<extra></extra>"
    )

    # ======================================
    # Trend Glow
    # ======================================
    fig.add_scatter(
        x=data["DATE"],
        y=data["TOTAL_INCIDENTS"],
        mode="lines",
        line=dict(
            color="rgba(166,226,46,0.18)",
            width=10,
            shape="spline"
        ),
        hoverinfo="skip",
        showlegend=False
    )

    # ======================================
    # Trend Line (Green)
    # ======================================
    fig.add_scatter(
        x=data["DATE"],
        y=data["TOTAL_INCIDENTS"],
        mode="lines+markers",
        name="Trend",
        line=dict(
            color="#A6E22E",
            width=4,
            shape="spline"
        ),
        marker=dict(
            size=8,
            color="#A6E22E",
            line=dict(
                color="white",
                width=1.5
            )
        ),
        hovertemplate="<b>%{x|%b %Y}</b><br><b>%{y:,.0f}</b> Trend<extra></extra>"
    )

    # ======================================
    # Peak Annotation
    # ======================================
    peak = data.loc[data["TOTAL_INCIDENTS"].idxmax()]

    fig.add_annotation(
        x=peak["DATE"],
        y=peak["TOTAL_INCIDENTS"],
        text=f"<b>Peak</b><br>{peak['TOTAL_INCIDENTS']:,.0f}",
        showarrow=True,
        arrowhead=2,
        ax=40,
        ay=-40,
        arrowcolor="#4FC3F7",
        bgcolor="rgba(20,20,20,0.95)",
        bordercolor="#4FC3F7",
        borderwidth=1,
        font=dict(
            color="white",
            size=11
        )
    )

    fig.update_layout(
        xaxis_title=None,
        yaxis_title="Incidents",
        bargap=0.35,
        hovermode="x unified",
        legend=dict(
            orientation="h",
            y=1.05,
            x=1,
            xanchor="right",
            font=dict(size=11)
        )
        
    )
    fig.update_yaxes(
    dtick=10
)

    style_chart(fig, 450)

    return dashboard_graph(fig)
# ==========================================================
# TOP INCIDENTS
# ==========================================================

def create_top_incidents_chart():

    data = get_top_incidents()

    # Sort so the largest value appears at the top
    data = data.sort_values(
        "TOTAL_INCIDENTS",
        ascending=True
    ).reset_index(drop=True)

    # Neutral colors + highlight the highest value
    colors = ["#5E6C84"] * len(data)
    colors[-1] = "#A6E500"      # Blue accent for cyber incidents

    fig = px.bar(
        data,
        x="TOTAL_INCIDENTS",
        y="COUNTRY",
        orientation="h"
    )

    fig.update_traces(

        marker=dict(
            color=colors,
            line=dict(
                color="rgba(255,255,255,0.25)",
                width=1
            ),
            cornerradius=8
        ),

        text=[
            f"{v:,.0f}"
            for v in data["TOTAL_INCIDENTS"]
        ],

        textposition="outside",

        cliponaxis=False,

        hovertemplate="<b>%{y}</b><br>%{x:,.0f} Incidents<extra></extra>"
    )

    # Ranking labels
    for i, row in data.iterrows():

        fig.add_annotation(

            x=0,

            y=row["COUNTRY"],

            text=f"<b>#{len(data)-i}</b>",

            xshift=-28,

            showarrow=False,

            font=dict(
                size=12,
                color="#559713"
            )

        )

    fig.update_layout(

        xaxis_title=None,

        yaxis_title=None,

        yaxis=dict(
            categoryorder="total ascending"
        )

    )

    style_chart(fig)

    return dashboard_graph(fig)

# ==========================================================
# FINANCIAL LOSS
# ==========================================================

def create_financial_loss_chart():

    data = get_financial_loss()

    # Sort from highest to lowest
    data = data.sort_values(
        "TOTAL_FINANCIAL_LOSS_MILLION",
        ascending=False
    )

    values = data["TOTAL_FINANCIAL_LOSS_MILLION"].tolist()

    colors = [
        "#A6E500" if i == 0 else "#1C2F4F"
        for i in range(len(values))
    ]

    fig = go.Figure()

    # Glow layer
    fig.add_bar(
        x=data["COUNTRY"],
        y=values,
        marker=dict(
            color="rgba(79,142,247,0.20)"
        ),
        width=0.75,
        hoverinfo="skip",
        showlegend=False
    )

    # Main bars
    fig.add_bar(
        x=data["COUNTRY"],
        y=values,
        text=[f"${v:,.0f}M" for v in values],
        textposition="outside",
        marker=dict(
            color=colors,
            line=dict(
                color="rgba(255,255,255,0.25)",
                width=1
            )
        ),
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Financial Loss: <b>$%{y:,.0f} Million</b>"
            "<extra></extra>"
        ),
        showlegend=False
    )

    fig.update_traces(
        marker_line_width=1,
        marker_cornerradius=8
    )

    fig.update_layout(

        barmode="overlay",

        xaxis_title=None,
        yaxis_title="Financial Loss (Million USD)",

        xaxis=dict(
            tickangle=-25
        ),

        margin=dict(
            t=40,
            r=20,
            l=20,
            b=40
        )

    )

    style_chart(fig, 430)

    return dashboard_graph(fig)
# ==========================================================
# COVID TREND
# ==========================================================

def create_covid_cases_chart():

    data = get_monthly_cases()

    fig = go.Figure()

    # Glow line
    fig.add_trace(
        go.Scatter(
            x=data["DATE"],
            y=data["MONTHLY_NEW_CASES"],
            mode="lines",
            line=dict(
                color="rgba(59,130,246,0.20)",
                width=10,
                shape="spline"
            ),
            hoverinfo="skip",
            showlegend=False
        )
    )

    # Main line + area
    fig.add_trace(
        go.Scatter(
            x=data["DATE"],
            y=data["MONTHLY_NEW_CASES"],
            mode="lines+markers",
            line=dict(
                color="#a6e500",
                width=4,
                shape="spline"
            ),
            marker=dict(
                size=6,
                color="#182D4E",
                line=dict(color="white", width=1)
            ),
            fill="tozeroy",
            fillcolor="rgba(59,130,246,0.15)",
            hovertemplate=
                "<b>%{x|%b %Y}</b><br>"
                "New Cases: <b>%{y:,}</b><extra></extra>",
            showlegend=False
        )
    )

    # Highlight highest point
    max_idx = data["MONTHLY_NEW_CASES"].idxmax()

    fig.add_trace(
        go.Scatter(
            x=[data.loc[max_idx, "DATE"]],
            y=[data.loc[max_idx, "MONTHLY_NEW_CASES"]],
            mode="markers+text",
            marker=dict(
                size=12,
                color="#a6e500",
                line=dict(color="white", width=2)
            ),
            text=["Peak"],
            textposition="top center",
            hoverinfo="skip",
            showlegend=False
        )
    )

    fig.update_layout(

        xaxis_title=None,
        yaxis_title="Monthly Cases",

        hovermode="x unified",

        margin=dict(
            t=35,
            r=20,
            l=20,
            b=20
        )
    )

    style_chart(fig, 430)

    return dashboard_graph(fig)

# ==========================================================
# DAILY VACCINATIONS
# ==========================================================

def create_vaccination_chart():

    data = get_daily_vaccinations()

    fig = go.Figure()

    # Glow Area
    fig.add_trace(
        go.Scatter(
            x=data["DATE"],
            y=data["DAILY_VACCINATIONS"],
            mode="lines",
            line=dict(
                color="rgba(166,229,0,0.18)",
                width=10,
                shape="spline"
            ),
            hoverinfo="skip",
            showlegend=False
        )
    )

    # Main Area Chart
    fig.add_trace(
        go.Scatter(
            x=data["DATE"],
            y=data["DAILY_VACCINATIONS"],
            mode="lines",
            line=dict(
                color="#A6E500",
                width=4,
                shape="spline"
            ),
            fill="tozeroy",
            fillcolor="rgba(166,229,0,0.20)",
            hovertemplate=
                "<b>%{x|%b %Y}</b><br>"
                "Daily Vaccinations: <b>%{y:,}</b>"
                "<extra></extra>",
            showlegend=False
        )
    )

    # Peak Vaccination Point
    peak = data.loc[data["DAILY_VACCINATIONS"].idxmax()]

    fig.add_trace(
        go.Scatter(
            x=[peak["DATE"]],
            y=[peak["DAILY_VACCINATIONS"]],
            mode="markers+text",
            marker=dict(
                size=12,
                color="#A6E500",
                line=dict(color="white", width=2)
            ),
            text=["Peak"],
            textposition="top center",
            hoverinfo="skip",
            showlegend=False
        )
    )

    fig.update_layout(

        xaxis_title=None,
        yaxis_title="Daily Vaccinations",

        hovermode="x unified",

        margin=dict(
            t=35,
            r=20,
            l=20,
            b=20
        )

    )

    style_chart(fig, 430)

    return dashboard_graph(fig)
## ==========================================================
# WORKPLACE MOBILITY
# ==========================================================

def create_workplace_chart():

    data = get_workplace_mobility()

    colors = [
        "#A6E500" if value >= 0 else "#EF4444"
        for value in data["WORKPLACES_CHANGE_PERC"]
    ]

    fig = go.Figure()

    fig.add_bar(
        x=data["DATE"],
        y=data["WORKPLACES_CHANGE_PERC"],

        marker=dict(
            color=colors,
            line=dict(
                color="rgba(255,255,255,0.15)",
                width=1
            )
        ),

        hovertemplate=
            "<b>%{x|%b %Y}</b><br>"
            "Mobility: <b>%{y:.1f}%</b>"
            "<extra></extra>",

        showlegend=False
    )

    fig.add_hline(
        y=0,
        line_dash="dash",
        line_color="rgba(255,255,255,0.35)"
    )

    fig.update_traces(
        marker_cornerradius=6
    )

    fig.update_layout(

        xaxis_title=None,
        yaxis_title="Mobility (%)",

        bargap=0.25,

        hovermode="x",

        margin=dict(
            t=35,
            r=20,
            l=20,
            b=20
        )

    )

    style_chart(fig, 420)

    return dashboard_graph(fig)
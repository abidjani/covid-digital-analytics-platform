from dashboard.components.graph import dashboard_graph
from dashboard.utils.chart_style import apply_chart_theme

import plotly.express as px

from dashboard.utils.data_loader import (
    get_monthly_cases,
    get_monthly_deaths,
    get_cases_vs_deaths,
    get_top_cases,
    get_top_deaths,
    get_vaccination_progress,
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

        font=dict(
            size=13
        ),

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
# MONTHLY CASES
# ==========================================================

def create_monthly_cases_chart():

    data = get_monthly_cases()

    fig = px.line(

        data,

        x="DATE",

        y="MONTHLY_NEW_CASES",

        line_shape="spline"

    )

    fig.update_traces(

        line=dict(
            width=4
        ),

        hovertemplate="<b>%{x}</b><br>%{y:,.0f} Cases<extra></extra>"

    )

    fig.update_layout(

        xaxis_title=None,

        yaxis_title="Cases"

    )

    style_chart(fig, 450)

    return dashboard_graph(fig)


# ==========================================================
# MONTHLY DEATHS
# ==========================================================

def create_monthly_deaths_chart():

    data = get_monthly_deaths()

    fig = px.line(

        data,

        x="DATE",

        y="MONTHLY_NEW_DEATHS",

        line_shape="spline"

    )

    fig.update_traces(

        line=dict(
            width=4
        ),

        hovertemplate="<b>%{x}</b><br>%{y:,.0f} Deaths<extra></extra>"

    )

    fig.update_layout(

        xaxis_title=None,

        yaxis_title="Deaths"

    )

    style_chart(fig)

    return dashboard_graph(fig)


# ==========================================================
# TOP COUNTRIES - CASES
# ==========================================================

def create_top_cases_chart():

    data = get_top_cases()

    fig = px.bar(

        data,

        x="TOTAL_CONFIRMED",

        y="COUNTRY",

        orientation="h"

    )

    fig.update_layout(

        xaxis_title="Confirmed Cases",

        yaxis_title=None,

        yaxis=dict(categoryorder="total ascending")

    )

    fig.update_traces(

        hovertemplate="<b>%{y}</b><br>%{x:,.0f} Cases<extra></extra>"

    )

    style_chart(fig)

    return dashboard_graph(fig)


# ==========================================================
# TOP COUNTRIES - DEATHS
# ==========================================================

def create_top_deaths_chart():

    data = get_top_deaths()

    fig = px.bar(

        data,

        x="TOTAL_DEATHS",

        y="COUNTRY",

        orientation="h"

    )

    fig.update_layout(

        xaxis_title="Deaths",

        yaxis_title=None,

        yaxis=dict(categoryorder="total ascending")

    )

    fig.update_traces(

        hovertemplate="<b>%{y}</b><br>%{x:,.0f} Deaths<extra></extra>"

    )

    style_chart(fig)

    return dashboard_graph(fig)


# ==========================================================
# CASES VS DEATHS
# ==========================================================

def create_cases_vs_deaths_chart():

    data = get_cases_vs_deaths()

    fig = px.line(

        data,

        x="DATE",

        y=[

            "MONTHLY_NEW_CASES",

            "MONTHLY_NEW_DEATHS"

        ]

    )

    fig.update_traces(

        line=dict(width=3)

    )

    fig.update_layout(

        xaxis_title=None,

        yaxis_title="Count"

    )

    style_chart(fig)

    return dashboard_graph(fig)


# ==========================================================
# VACCINATION
# ==========================================================

def create_vaccination_progress_chart():

    data = get_vaccination_progress()

    fig = px.bar(

        data,

        x="COUNTRY",

        y="PEOPLE_FULLY_VACCINATED"

    )

    fig.update_layout(

        xaxis_title=None,

        yaxis_title="People",

        yaxis_tickformat="~s"

    )

    fig.update_traces(

        hovertemplate="<b>%{x}</b><br>%{y:,.0f}<extra></extra>"

    )

    style_chart(fig, 420)

    return dashboard_graph(fig)         
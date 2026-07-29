from dashboard.components.graph import dashboard_graph
from dashboard.utils.chart_style import apply_chart_theme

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

    fig = px.line(

        data,

        x="DATE",

        y="TOTAL_INCIDENTS",

        line_shape="spline"

    )

    fig.update_traces(

        line=dict(width=4),

        hovertemplate="<b>%{x}</b><br>%{y:,.0f} Incidents<extra></extra>"

    )

    fig.update_layout(

        xaxis_title=None,

        yaxis_title="Incidents"

    )

    style_chart(fig, 450)

    return dashboard_graph(fig)


# ==========================================================
# TOP INCIDENTS
# ==========================================================

def create_top_incidents_chart():

    data = get_top_incidents()

    fig = px.bar(

        data,

        x="TOTAL_INCIDENTS",

        y="COUNTRY",

        orientation="h"

    )

    fig.update_layout(

        xaxis_title="Incidents",

        yaxis_title=None,

        yaxis=dict(categoryorder="total ascending")

    )

    style_chart(fig)

    return dashboard_graph(fig)


# ==========================================================
# FINANCIAL LOSS
# ==========================================================

def create_financial_loss_chart():

    data = get_financial_loss()

    fig = px.bar(

        data,

        x="TOTAL_FINANCIAL_LOSS_MILLION",

        y="COUNTRY",

        orientation="h"

    )

    fig.update_layout(

        xaxis_title="Loss (Million)",

        yaxis_title=None,

        yaxis=dict(categoryorder="total ascending")

    )

    style_chart(fig)

    return dashboard_graph(fig)


# ==========================================================
# COVID TREND
# ==========================================================

def create_covid_cases_chart():

    data = get_monthly_cases()

    fig = px.line(

        data,

        x="DATE",

        y="MONTHLY_NEW_CASES",

        line_shape="spline"

    )

    fig.update_traces(

        line=dict(width=4)

    )

    fig.update_layout(

        xaxis_title=None,

        yaxis_title="Cases"

    )

    style_chart(fig)

    return dashboard_graph(fig)


# ==========================================================
# DAILY VACCINATIONS
# ==========================================================

def create_vaccination_chart():

    data = get_daily_vaccinations()

    fig = px.line(

        data,

        x="DATE",

        y="DAILY_VACCINATIONS",

        line_shape="spline"

    )

    fig.update_traces(

        line=dict(width=4)

    )

    fig.update_layout(

        xaxis_title=None,

        yaxis_title="Vaccinations"

    )

    style_chart(fig)

    return dashboard_graph(fig)


# ==========================================================
# WORKPLACE MOBILITY
# ==========================================================

def create_workplace_chart():

    data = get_workplace_mobility()

    fig = px.line(

        data,

        x="DATE",

        y="WORKPLACES_CHANGE_PERC",

        line_shape="spline"

    )

    fig.update_traces(

        line=dict(width=4)

    )

    fig.update_layout(

        xaxis_title=None,

        yaxis_title="Workplace %"

    )

    style_chart(fig, 420)

    return dashboard_graph(fig)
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


# ==========================================================
# MONTHLY INCIDENTS
# ==========================================================

def create_monthly_incidents_chart():

    df = get_monthly_incidents()

    fig = px.line(
        df,
        x="DATE",
        y="TOTAL_INCIDENTS",
        markers=True
    )

    fig.update_layout(
        title=None,
        xaxis_title=None,
        yaxis_title="Incidents"
    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)


# ==========================================================
# TOP INCIDENTS
# ==========================================================

def create_top_incidents_chart():

    df = get_top_incidents()

    fig = px.bar(
        df,
        x="TOTAL_INCIDENTS",
        y="COUNTRY",
        orientation="h"
    )

    fig.update_layout(
        title=None,
        xaxis_title="Incidents",
        yaxis_title=None,
        yaxis=dict(categoryorder="total ascending")
    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)


# ==========================================================
# FINANCIAL LOSS
# ==========================================================

def create_financial_loss_chart():

    df = get_financial_loss()

    fig = px.bar(
        df,
        x="TOTAL_FINANCIAL_LOSS_MILLION",
        y="COUNTRY",
        orientation="h"
    )

    fig.update_layout(
        title=None,
        xaxis_title="Loss (Million)",
        yaxis_title=None,
        yaxis=dict(categoryorder="total ascending")
    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)


# ==========================================================
# AFFECTED USERS
# ==========================================================

def create_affected_users_chart():

    df = get_affected_users()

    fig = px.bar(
        df,
        x="TOTAL_AFFECTED_USERS",
        y="COUNTRY",
        orientation="h"
    )

    fig.update_layout(
        title=None,
        xaxis_title="Affected Users",
        yaxis_title=None,
        yaxis=dict(categoryorder="total ascending")
    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)


# ==========================================================
# RESOLUTION TIME
# ==========================================================

def create_resolution_time_chart():

    df = get_resolution_time()

    fig = px.bar(
        df,
        x="AVG_RESOLUTION_TIME_HOURS",
        y="COUNTRY",
        orientation="h"
    )

    fig.update_layout(
        title=None,
        xaxis_title="Hours",
        yaxis_title=None,
        yaxis=dict(categoryorder="total ascending")
    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)
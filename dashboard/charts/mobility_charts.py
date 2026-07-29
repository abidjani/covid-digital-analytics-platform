import plotly.express as px

from dashboard.utils.chart_style import apply_chart_theme
from dashboard.components.graph import dashboard_graph

from dashboard.utils.data_loader import (
    get_workplace_mobility,
    get_residential_mobility,
    get_retail_mobility,
    get_parks_mobility,
    get_mobility_comparison
)


# ==========================================================
# WORKPLACE MOBILITY
# ==========================================================

def create_workplace_mobility_chart():

    df = get_workplace_mobility()

    fig = px.line(
        df,
        x="DATE",
        y="WORKPLACES_CHANGE_PERC",
        markers=True
    )

    fig.update_layout(
        title="",
        xaxis_title="Date",
        yaxis_title="% Change"
    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)


# ==========================================================
# RESIDENTIAL MOBILITY
# ==========================================================

def create_residential_mobility_chart():

    df = get_residential_mobility()

    fig = px.line(
        df,
        x="DATE",
        y="RESIDENTIAL_CHANGE_PERC",
        markers=True
    )

    fig.update_layout(
        title="",
        xaxis_title="Date",
        yaxis_title="% Change"
    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)


# ==========================================================
# RETAIL MOBILITY
# ==========================================================

def create_retail_mobility_chart():

    df = get_retail_mobility()

    fig = px.bar(
        df,
        x="COUNTRY",
        y="RETAIL_AND_RECREATION_CHANGE_PERC"
    )

    fig.update_layout(
        title="",
        xaxis_title="Country",
        yaxis_title="% Change"
    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)


# ==========================================================
# PARKS MOBILITY
# ==========================================================

def create_parks_mobility_chart():

    df = get_parks_mobility()

    fig = px.bar(
        df,
        x="COUNTRY",
        y="PARKS_CHANGE_PERC"
    )

    fig.update_layout(
        title="",
        xaxis_title="Country",
        yaxis_title="% Change"
    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)


# ==========================================================
# WORKPLACE VS RESIDENTIAL
# ==========================================================

def create_mobility_comparison_chart():

    df = get_mobility_comparison()

    fig = px.line(
        df,
        x="DATE",
        y=[
            "WORKPLACES_CHANGE_PERC",
            "RESIDENTIAL_CHANGE_PERC"
        ],
        markers=True
    )

    fig.update_layout(
        title="",
        xaxis_title="Date",
        yaxis_title="% Change",
        legend_title=""
    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)
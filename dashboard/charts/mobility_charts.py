import plotly.express as px
import plotly.graph_objects as go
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

    df = get_workplace_mobility().sort_values("DATE")

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df["DATE"],
            y=df["WORKPLACES_CHANGE_PERC"],

            mode="lines+markers",

            line=dict(
                color="#A6E500",
                width=3,
                shape="spline"
            ),

            marker=dict(
                size=6,
                color="#A6E500",
                line=dict(
                    color="white",
                    width=1.5
                )
            ),

            fill="tozeroy",
            fillcolor="rgba(166,229,0,0.18)",

            hovertemplate=
            "<b>%{x}</b><br>"
            "Mobility Change: <b>%{y:.1f}%</b>"
            "<extra></extra>",

            showlegend=False
        )
    )

    # ---------------------------------------------------------
    # Latest Value
    # ---------------------------------------------------------
    latest = df.iloc[-1]

    fig.add_annotation(
        x=latest["DATE"],
        y=latest["WORKPLACES_CHANGE_PERC"],
        text=f"{latest['WORKPLACES_CHANGE_PERC']:.1f}%",
        showarrow=False,
        xshift=25,
        font=dict(
            color="#A6E500",
            size=11
        )
    )

    # ---------------------------------------------------------
    # Highest Mobility
    # ---------------------------------------------------------
    peak = df.loc[df["WORKPLACES_CHANGE_PERC"].idxmax()]

    fig.add_annotation(
        x=peak["DATE"],
        y=peak["WORKPLACES_CHANGE_PERC"],
        text="Peak",
        showarrow=True,
        arrowhead=2,
        ax=35,
        ay=-35,
        bgcolor="#1B1B1B",
        bordercolor="#A6E500",
        borderwidth=1,
        font=dict(
            color="white",
            size=10
        )
    )

    fig.update_layout(

        title=None,

        hovermode="x unified",

        margin=dict(
            t=25,
            l=20,
            r=40,
            b=20
        ),

        xaxis=dict(
            title=None,
            showgrid=False,
            zeroline=False
        ),

        yaxis=dict(
            title="% Change",
            showgrid=True,
            gridcolor="rgba(255,255,255,0.08)",
            zeroline=False
        )

    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)

# ==========================================================
# RESIDENTIAL MOBILITY
# ==========================================================

def create_residential_mobility_chart():

    df = get_residential_mobility().sort_values("DATE")

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df["DATE"],
            y=df["RESIDENTIAL_CHANGE_PERC"],

            mode="lines+markers",

            line=dict(
                color="#A6E500",
                width=3,
                shape="spline"
            ),

            marker=dict(
                size=6,
                color="#A6E500",
                line=dict(
                    color="white",
                    width=1.5
                )
            ),

            hovertemplate=
            "<b>%{x}</b><br>"
            "Residential Change: <b>%{y:.1f}%</b>"
            "<extra></extra>",

            showlegend=False
        )
    )

    latest = df.iloc[-1]

    fig.add_annotation(
        x=latest["DATE"],
        y=latest["RESIDENTIAL_CHANGE_PERC"],
        text=f"{latest['RESIDENTIAL_CHANGE_PERC']:.1f}%",
        showarrow=False,
        xshift=25,
        font=dict(
            color="#A6E500",
            size=11
        )
    )

    fig.update_layout(

        title=None,

        hovermode="x unified",

        margin=dict(
            t=25,
            l=20,
            r=40,
            b=20
        ),

        xaxis=dict(
            title=None,
            showgrid=False
        ),

        yaxis=dict(
            title="% Change",
            showgrid=True,
            gridcolor="rgba(255,255,255,0.08)",
            zeroline=False
        )

    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)


# ==========================================================
# RETAIL MOBILITY
# ==========================================================

def create_retail_mobility_chart():

    df = get_retail_mobility().sort_values(
        "RETAIL_AND_RECREATION_CHANGE_PERC",
        ascending=True
    )

    fig = go.Figure()

    # Stem lines
    for _, row in df.iterrows():
        fig.add_shape(
            type="line",
            x0=row["COUNTRY"],
            x1=row["COUNTRY"],
            y0=0,
            y1=row["RETAIL_AND_RECREATION_CHANGE_PERC"],
            line=dict(
                color="#7FC700",
                width=2
            )
        )

    # Markers
    fig.add_trace(
        go.Scatter(
            x=df["COUNTRY"],
            y=df["RETAIL_AND_RECREATION_CHANGE_PERC"],

            mode="markers+text",

            marker=dict(
                size=12,
                color="#A6E500",
                line=dict(
                    color="white",
                    width=2
                )
            ),

            text=[
                f"{v:.1f}%"
                for v in df["RETAIL_AND_RECREATION_CHANGE_PERC"]
            ],

            textposition="top center",

            hovertemplate=
            "<b>%{x}</b><br>"
            "Retail Mobility: <b>%{y:.1f}%</b>"
            "<extra></extra>",

            showlegend=False
        )
    )

    fig.update_layout(

        title=None,

        margin=dict(
            t=25,
            l=20,
            r=20,
            b=60
        ),

        xaxis=dict(
            title=None,
            showgrid=False
        ),

        yaxis=dict(
            title="% Change",
            showgrid=True,
            gridcolor="rgba(255,255,255,0.08)",
            zeroline=True,
            zerolinecolor="gray"
        )

    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)
# ==========================================================
# PARKS MOBILITY
# ==========================================================

def create_parks_mobility_chart():

    df = get_parks_mobility().sort_values(
        "PARKS_CHANGE_PERC",
        ascending=True
    )

    fig = go.Figure()

    # ---------------------------------------------------------
    # Reference Line
    # ---------------------------------------------------------
    fig.add_trace(
        go.Scatter(
            x=[0] * len(df),
            y=df["COUNTRY"],
            mode="markers",
            marker=dict(
                size=1,
                color="rgba(0,0,0,0)"
            ),
            hoverinfo="skip",
            showlegend=False
        )
    )

    # ---------------------------------------------------------
    # Connector Lines
    # ---------------------------------------------------------
    for _, row in df.iterrows():
        fig.add_shape(
            type="line",
            x0=0,
            x1=row["PARKS_CHANGE_PERC"],
            y0=row["COUNTRY"],
            y1=row["COUNTRY"],
            line=dict(
                color="#7FC700",
                width=2
            )
        )

    # ---------------------------------------------------------
    # Dots
    # ---------------------------------------------------------
    fig.add_trace(
        go.Scatter(
            x=df["PARKS_CHANGE_PERC"],
            y=df["COUNTRY"],

            mode="markers+text",

            marker=dict(
                size=14,
                color="#A6E500",
                line=dict(
                    color="white",
                    width=2
                )
            ),

            text=[
                f"{v:.1f}%"
                for v in df["PARKS_CHANGE_PERC"]
            ],

            textposition="middle right",

            hovertemplate=
            "<b>%{y}</b><br>"
            "Parks Mobility: <b>%{x:.1f}%</b>"
            "<extra></extra>",

            showlegend=False
        )
    )

    fig.update_layout(

        title=None,

        margin=dict(
            t=25,
            l=20,
            r=40,
            b=20
        ),

        xaxis=dict(
            title="% Change",
            showgrid=True,
            gridcolor="rgba(255,255,255,0.08)",
            zeroline=True,
            zerolinecolor="gray"
        ),

        yaxis=dict(
            title=None,
            showgrid=False
        )

    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)


# ==========================================================
# WORKPLACE VS RESIDENTIAL
# ==========================================================

def create_mobility_comparison_chart():

    df = get_mobility_comparison().sort_values("DATE")

    fig = go.Figure()

    # ---------------------------------------------------------
    # Workplace Mobility
    # ---------------------------------------------------------
    fig.add_trace(
        go.Scatter(
            x=df["DATE"],
            y=df["WORKPLACES_CHANGE_PERC"],

            mode="lines+markers",

            name="Workplace",

            line=dict(
                color="#A6E500",
                width=3,
                shape="spline"
            ),

            marker=dict(
                size=7,
                color="#A6E500",
                line=dict(
                    color="white",
                    width=1.5
                )
            ),

            hovertemplate=
            "<b>%{x}</b><br>"
            "Workplace: <b>%{y:.1f}%</b>"
            "<extra></extra>"
        )
    )

    # ---------------------------------------------------------
    # Residential Mobility
    # ---------------------------------------------------------
    fig.add_trace(
        go.Scatter(
            x=df["DATE"],
            y=df["RESIDENTIAL_CHANGE_PERC"],

            mode="lines+markers",

            name="Residential",

            line=dict(
                color="#F59E0B",
                width=3,
                dash="dash",
                shape="spline"
            ),

            marker=dict(
                size=7,
                color="#F59E0B",
                line=dict(
                    color="white",
                    width=1.5
                )
            ),

            hovertemplate=
            "<b>%{x}</b><br>"
            "Residential: <b>%{y:.1f}%</b>"
            "<extra></extra>"
        )
    )

    # ---------------------------------------------------------
    # Latest Value Labels
    # ---------------------------------------------------------
    latest = df.iloc[-1]

    fig.add_annotation(
        x=latest["DATE"],
        y=latest["WORKPLACES_CHANGE_PERC"],
        text=f"{latest['WORKPLACES_CHANGE_PERC']:.1f}%",
        showarrow=False,
        xshift=25,
        font=dict(
            color="#A6E500",
            size=11
        )
    )

    fig.add_annotation(
        x=latest["DATE"],
        y=latest["RESIDENTIAL_CHANGE_PERC"],
        text=f"{latest['RESIDENTIAL_CHANGE_PERC']:.1f}%",
        showarrow=False,
        xshift=25,
        font=dict(
            color="#F59E0B",
            size=11
        )
    )

    # ---------------------------------------------------------
    # Peak Workplace
    # ---------------------------------------------------------
    peak = df.loc[df["WORKPLACES_CHANGE_PERC"].idxmax()]

    fig.add_annotation(
        x=peak["DATE"],
        y=peak["WORKPLACES_CHANGE_PERC"],
        text="Peak Workplace",
        showarrow=True,
        arrowhead=2,
        ax=35,
        ay=-35,
        bgcolor="#1B1B1B",
        bordercolor="#A6E500",
        borderwidth=1,
        font=dict(
            color="white",
            size=10
        )
    )

    # ---------------------------------------------------------
    # Peak Residential
    # ---------------------------------------------------------
    peak_res = df.loc[df["RESIDENTIAL_CHANGE_PERC"].idxmax()]

    fig.add_annotation(
        x=peak_res["DATE"],
        y=peak_res["RESIDENTIAL_CHANGE_PERC"],
        text="Peak Residential",
        showarrow=True,
        arrowhead=2,
        ax=-35,
        ay=-35,
        bgcolor="#1B1B1B",
        bordercolor="#F59E0B",
        borderwidth=1,
        font=dict(
            color="white",
            size=10
        )
    )

    # ---------------------------------------------------------
    # Layout
    # ---------------------------------------------------------
    fig.update_layout(

        title=None,

        hovermode="x unified",

        margin=dict(
            t=25,
            l=20,
            r=45,
            b=20
        ),

        xaxis=dict(
            title=None,
            showgrid=False,
            zeroline=False
        ),

        yaxis=dict(
            title="% Change",
            showgrid=True,
            gridcolor="rgba(255,255,255,0.08)",
            zeroline=False
        ),

        legend=dict(
            orientation="h",
            y=1.08,
            x=1,
            xanchor="right",
            bgcolor="rgba(0,0,0,0)"
        )

    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)
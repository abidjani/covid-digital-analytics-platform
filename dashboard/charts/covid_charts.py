from dashboard.components.graph import dashboard_graph
from dashboard.utils.chart_style import apply_chart_theme
from plotly.subplots import make_subplots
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

    # Find peak
    peak = data.loc[data["MONTHLY_NEW_CASES"].idxmax()]
    peak_date = peak["DATE"]
    peak_cases = peak["MONTHLY_NEW_CASES"]

    # Create empty figure
    fig = px.line(
        data,
        x="DATE",
        y="MONTHLY_NEW_CASES",
        line_shape="spline"
    )

    # Remove default trace
    fig.data = ()

    # ==========================
    # Glow Layer 1
    # ==========================
    fig.add_scatter(
        x=data["DATE"],
        y=data["MONTHLY_NEW_CASES"],
        mode="lines",
        line=dict(
            color="rgba(168,230,29,0.08)",
            width=16,
            shape="spline"
        ),
        hoverinfo="skip",
        showlegend=False
    )

    # ==========================
    # Glow Layer 2
    # ==========================
    fig.add_scatter(
        x=data["DATE"],
        y=data["MONTHLY_NEW_CASES"],
        mode="lines",
        line=dict(
            color="rgba(168,230,29,0.18)",
            width=10,
            shape="spline"
        ),
        hoverinfo="skip",
        showlegend=False
    )

    # ==========================
    # Main Line + Area
    # ==========================
    fig.add_scatter(
        x=data["DATE"],
        y=data["MONTHLY_NEW_CASES"],
        mode="lines",
        line=dict(
            color="#A8E61D",
            width=4,
            shape="spline"
        ),
        fill="tozeroy",
        fillcolor="rgba(168,230,29,0.18)",
        hovertemplate="<b>%{x|%b %Y}</b><br><b>%{y:,.0f}</b> Cases<extra></extra>",
        name="Monthly Cases"
    )

    # ==========================
    # Peak Marker
    # ==========================
    fig.add_scatter(
        x=[peak_date],
        y=[peak_cases],
        mode="markers",
        marker=dict(
            size=18,
            color="#FFFFFF",
            line=dict(
                color="#A8E61D",
                width=5
            )
        ),
        hoverinfo="skip",
        showlegend=False
    )

    # ==========================
    # Peak Annotation
    # ==========================
    fig.add_annotation(
        x=peak_date,
        y=peak_cases,
        text=(
            "<b>🚀 Peak Cases</b><br>"
            f"{peak_cases:,.0f}<br>"
            f"{peak_date.strftime('%b %Y')}"
        ),
        showarrow=True,
        arrowhead=2,
        arrowsize=1,
        arrowwidth=2,
        arrowcolor="#A8E61D",
        ax=120,
        ay=-90,
        bgcolor="rgba(20,20,20,0.95)",
        bordercolor="#A8E61D",
        borderwidth=1.5,
        borderpad=8,
        font=dict(
            color="white",
            size=12
        )
    )

    fig.update_layout(
        xaxis_title=None,
        yaxis_title="Cases",
        hovermode="x unified"
    )

    style_chart(fig, 450)

    return dashboard_graph(fig)

# ==========================================================
# MONTHLY DEATHS
# ==========================================================

def create_monthly_deaths_chart():

    data = get_monthly_deaths()

    peak = data.loc[data["MONTHLY_NEW_DEATHS"].idxmax()]

    fig = px.scatter()

    # -----------------------------
    # Stem Lines
    # -----------------------------
    for _, row in data.iterrows():

        fig.add_shape(
            type="line",
            x0=row["DATE"],
            x1=row["DATE"],
            y0=0,
            y1=row["MONTHLY_NEW_DEATHS"],
            line=dict(
                color="rgba(255,90,90,0.45)",
                width=2
            )
        )

    # -----------------------------
    # Glow Layer
    # -----------------------------
    fig.add_scatter(
        x=data["DATE"],
        y=data["MONTHLY_NEW_DEATHS"],
        mode="markers",
        marker=dict(
            size=18,
            color="rgba(255,80,80,0.20)"
        ),
        hoverinfo="skip",
        showlegend=False
    )

    # -----------------------------
    # Main Dots
    # -----------------------------
    fig.add_scatter(
        x=data["DATE"],
        y=data["MONTHLY_NEW_DEATHS"],
        mode="markers",
        marker=dict(
            size=10,
            color="#FF5B5B",
            line=dict(
                color="white",
                width=1.5
            )
        ),
        name="Deaths",
        hovertemplate="<b>%{x|%b %Y}</b><br><b>%{y:,.0f}</b> Deaths<extra></extra>"
    )

    # -----------------------------
    # Peak Annotation
    # -----------------------------
    fig.add_annotation(
        x=peak["DATE"],
        y=peak["MONTHLY_NEW_DEATHS"],
        text=f"<b>Peak</b><br>{peak['MONTHLY_NEW_DEATHS']:,.0f}",
        showarrow=True,
        arrowhead=2,
        arrowcolor="#FF5B5B",
        bgcolor="rgba(20,20,20,.9)",
        bordercolor="#FF5B5B",
        font=dict(color="white")
    )

    fig.update_layout(
        xaxis_title=None,
        yaxis_title="Deaths"
    )

    style_chart(fig, 430)

    return dashboard_graph(fig)
# ==========================================================
# TOP COUNTRIES - CASES
# ==========================================================

def create_top_cases_chart():

    data = get_top_cases()

    data = data.sort_values(
        "TOTAL_CONFIRMED",
        ascending=True
    ).reset_index(drop=True)

    colors = ["#5E6C84"] * len(data)
    colors[-1] = "#A8E61D"

    fig = px.bar(
        data,
        x="TOTAL_CONFIRMED",
        y="COUNTRY",
        orientation="h"
    )

    fig.update_traces(

        marker=dict(
            color=colors,
            line=dict(
                color="rgba(255,255,255,.25)",
                width=1
            )
        ),

        text=[
            f"{v:,.0f}"
            for v in data["TOTAL_CONFIRMED"]
        ],

        textposition="outside",

        cliponaxis=False,

        hovertemplate="<b>%{y}</b><br>%{x:,.0f} Cases<extra></extra>"
    )

    # Rounded bars
    fig.update_traces(marker=dict(cornerradius=8))

    # Rank labels
    for i, row in data.iterrows():

        fig.add_annotation(

            x=0,

            y=row["COUNTRY"],

            text=f"<b>#{len(data)-i}</b>",

            xshift=-30,

            showarrow=False,

            font=dict(
                size=12,
                color="#A8E61D"
            )

        )

    fig.update_layout(

        xaxis_title=None,

        yaxis_title=None,

        yaxis=dict(
            categoryorder="total ascending"
        )

    )

    style_chart(fig, 430)

    return dashboard_graph(fig)


# ==========================================================
# TOP COUNTRIES - DEATHS
# ==========================================================

def create_top_deaths_chart():

    data = get_top_deaths()

    data = data.sort_values(
        "TOTAL_DEATHS",
        ascending=True
    ).reset_index(drop=True)

    fig = px.scatter()

    # -----------------------------
    # Reference Lines
    # -----------------------------
    for _, row in data.iterrows():

        fig.add_shape(
            type="line",
            x0=0,
            x1=row["TOTAL_DEATHS"],
            y0=row["COUNTRY"],
            y1=row["COUNTRY"],
            line=dict(
                color="rgba(255,255,255,0.12)",
                width=2
            )
        )

    # -----------------------------
    # Glow Layer
    # -----------------------------
    fig.add_scatter(
        x=data["TOTAL_DEATHS"],
        y=data["COUNTRY"],
        mode="markers",
        marker=dict(
            size=22,
            color="rgba(255,90,90,.18)"
        ),
        hoverinfo="skip",
        showlegend=False
    )

    # -----------------------------
    # Main Dots
    # -----------------------------
    fig.add_scatter(
        x=data["TOTAL_DEATHS"],
        y=data["COUNTRY"],
        mode="markers+text",
        text=[f"{v:,.0f}" for v in data["TOTAL_DEATHS"]],
        textposition="middle right",
        marker=dict(
            size=12,
            color="#FF5B5B",
            line=dict(
                color="white",
                width=1.5
            )
        ),
        hovertemplate="<b>%{y}</b><br>%{x:,.0f} Deaths<extra></extra>"
    )

    fig.update_layout(
        xaxis_title=None,
        yaxis_title=None
    )

    style_chart(fig, 430)

    return dashboard_graph(fig)


# ==========================================================
# CASES VS DEATHS
# ==========================================================


def create_cases_vs_deaths_chart():

    data = get_cases_vs_deaths()

    fig = make_subplots(specs=[[{"secondary_y": True}]])

    # ======================================================
    # CASES GLOW
    # ======================================================
    fig.add_scatter(
        x=data["DATE"],
        y=data["MONTHLY_NEW_CASES"],
        mode="lines",
        line=dict(
            color="rgba(168,230,29,0.10)",
            width=12,
            shape="spline"
        ),
        hoverinfo="skip",
        showlegend=False,
        secondary_y=False
    )

    # ======================================================
    # CASES
    # ======================================================
    fig.add_scatter(
        x=data["DATE"],
        y=data["MONTHLY_NEW_CASES"],
        mode="lines+markers",
        name="Cases",
        line=dict(
            color="#A8E61D",
            width=4,
            shape="spline"
        ),
        marker=dict(
            size=5,
            color="#A8E61D",
            line=dict(
                color="white",
                width=1
            )
        ),
        fill="tozeroy",
        fillcolor="rgba(168,230,29,0.08)",
        hovertemplate="<b>%{x|%b %Y}</b><br><b>%{y:,.0f}</b> Cases<extra></extra>",
        secondary_y=False
    )

    # ======================================================
    # DEATHS GLOW
    # ======================================================
    fig.add_scatter(
    x=data["DATE"],
    y=data["MONTHLY_NEW_DEATHS"],
    mode="lines",
    line=dict(
        color="rgba(229,57,53,0.18)",
        width=10,
        shape="spline"
    ),
    hoverinfo="skip",
    showlegend=False,
    secondary_y=True
)

    # ======================================================
    # DEATHS
    # ======================================================
    fig.add_scatter(
        x=data["DATE"],
        y=data["MONTHLY_NEW_DEATHS"],
        mode="lines+markers",
        name="Deaths",
        line=dict(
            color="#E53935",
            width=3,
            shape="spline"
        ),
        marker=dict(
            size=5,
            color="#E53935",
            line=dict(
                color="white",
                width=1
            )
        ),
        hovertemplate="<b>%{x|%b %Y}</b><br><b>%{y:,.0f}</b> Deaths<extra></extra>",
        secondary_y=True
    )

    # ======================================================
    # PEAK CASES
    # ======================================================
    peak_cases = data.loc[data["MONTHLY_NEW_CASES"].idxmax()]

    fig.add_annotation(
        x=peak_cases["DATE"],
        y=peak_cases["MONTHLY_NEW_CASES"],
        text=f"<b>Peak Cases</b><br>{peak_cases['MONTHLY_NEW_CASES']:,.0f}",
        showarrow=True,
        arrowhead=2,
        arrowcolor="#A8E61D",
        bgcolor="rgba(20,20,20,0.95)",
        bordercolor="#A8E61D",
        borderwidth=1,
        font=dict(color="white", size=11)
    )

    # ======================================================
    # PEAK DEATHS
    # ======================================================
    peak_deaths = data.loc[data["MONTHLY_NEW_DEATHS"].idxmax()]

    fig.add_annotation(
        x=peak_deaths["DATE"],
        y=peak_deaths["MONTHLY_NEW_DEATHS"],
        text=f"<b>Peak Deaths</b><br>{peak_deaths['MONTHLY_NEW_DEATHS']:,.0f}",
        showarrow=True,
        arrowhead=2,
        arrowcolor="#E53935",
        bgcolor="rgba(20,20,20,0.95)",
        bordercolor="#E53935",
        borderwidth=1,
        font=dict(color="white", size=11),
        yref="y2"
    )

    fig.update_yaxes(
        title_text="Cases",
        secondary_y=False
    )

    fig.update_yaxes(
        title_text="Deaths",
        secondary_y=True
    )

    fig.update_layout(
        xaxis_title=None,
        hovermode="x unified",
        legend=dict(
            orientation="h",
            y=1.05,
            x=1,
            xanchor="right"
        )
    )

    style_chart(fig, 430)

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
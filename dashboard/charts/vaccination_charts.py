import plotly.express as px
import plotly.graph_objects as go

from dashboard.utils.chart_style import apply_chart_theme
from dashboard.components.graph import dashboard_graph

from dashboard.utils.data_loader import (
    get_total_vaccinations,
    get_people_vaccinated,
    get_fully_vaccinated,
    get_daily_vaccinations,
    get_vaccination_comparison
)

# ==========================================================
# TOTAL VACCINATIONS
# ==========================================================

def create_total_vaccinations_chart():

    df = get_total_vaccinations().sort_values(
        "TOTAL_VACCINATIONS",
        ascending=False
    )

    fig = go.Figure()

    # ----------------------------------------------------------
    # Columns
    # ----------------------------------------------------------
    fig.add_trace(
        go.Bar(
            x=df["COUNTRY"],
            y=df["TOTAL_VACCINATIONS"],

            name="Total Vaccinations",

            marker=dict(
                color="rgba(166,229,0,0.25)",
                line=dict(
                    color="#A6E500",
                    width=1.2
                )
            ),

            text=[f"{v:,.0f}" for v in df["TOTAL_VACCINATIONS"]],
            textposition="outside",

            hovertemplate=
            "<b>%{x}</b><br>"
            "Total Vaccinations: <b>%{y:,.0f}</b>"
            "<extra></extra>"
        )
    )

    # ----------------------------------------------------------
    # Trend Line
    # ----------------------------------------------------------
    fig.add_trace(
        go.Scatter(
            x=df["COUNTRY"],
            y=df["TOTAL_VACCINATIONS"],

            mode="lines+markers",

            name="Trend",

            line=dict(
                color="#A6E500",
                width=3,
                shape="spline"
            ),

            marker=dict(
                size=8,
                color="#A6E500",
                line=dict(
                    color="white",
                    width=2
                )
            ),

            hoverinfo="skip"
        )
    )

    fig.update_layout(

        title=None,

        xaxis_title=None,
        yaxis_title="Total Vaccinations",

        hovermode="x unified",

        margin=dict(
            t=25,
            l=20,
            r=20,
            b=20
        ),

        bargap=0.35,

        xaxis=dict(
            tickangle=-25,
            showgrid=False
        ),

        yaxis=dict(
            showgrid=True,
            gridcolor="rgba(255,255,255,0.08)",
            zeroline=False
        ),

        legend=dict(
            orientation="h",
            y=1.05,
            x=1,
            xanchor="right"
        )

    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)


# ==========================================================
# PEOPLE VACCINATED
# ==========================================================

def create_people_vaccinated_chart():

    df = get_people_vaccinated().sort_values(
        "PEOPLE_VACCINATED",
        ascending=True
    )

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=df["PEOPLE_VACCINATED"],
            y=df["COUNTRY"],
            orientation="h",

            marker=dict(
                color="#A6E500",
                line=dict(
                    color="#D8FF73",
                    width=1.5
                )
            ),

            text=[f"{v:,.0f}" for v in df["PEOPLE_VACCINATED"]],
            textposition="outside",

            hovertemplate=
            "<b>%{y}</b><br>"
            "People Vaccinated: <b>%{x:,.0f}</b>"
            "<extra></extra>",

            showlegend=False
        )
    )

    fig.update_layout(

        title=None,

        xaxis_title="People Vaccinated",
        yaxis_title=None,

        margin=dict(
            t=25,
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
            categoryorder="total ascending",
            showgrid=False
        )

    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)
# ==========================================================
# FULLY VACCINATED
# ==========================================================

# ==========================================================
# FULLY VACCINATED
# ==========================================================

def create_fully_vaccinated_chart():

    df = get_fully_vaccinated().sort_values(
        "PEOPLE_FULLY_VACCINATED",
        ascending=False
    )

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=df["COUNTRY"],
            y=df["PEOPLE_FULLY_VACCINATED"],

            marker=dict(
                color="#A6E500",
                line=dict(
                    color="#D8FF73",
                    width=1.5
                )
            ),

            text=[f"{v:,.0f}" for v in df["PEOPLE_FULLY_VACCINATED"]],
            textposition="outside",

            hovertemplate=
            "<b>%{x}</b><br>"
            "Fully Vaccinated: <b>%{y:,.0f}</b>"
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

        bargap=0.35,

        xaxis=dict(
            title=None,
            tickangle=-25,
            showgrid=False,
            zeroline=False
        ),

        yaxis=dict(
            title="People Fully Vaccinated",
            showgrid=True,
            gridcolor="rgba(255,255,255,0.08)",
            zeroline=False
        )

    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)
# ==========================================================
# DAILY VACCINATIONS
# ==========================================================

def create_daily_vaccinations_chart():

    df = get_daily_vaccinations().sort_values("DATE")

    peak = df.loc[df["DAILY_VACCINATIONS"].idxmax()]

    fig = go.Figure()

    # ---------------------------------------------------------
    # Area Fill
    # ---------------------------------------------------------
    fig.add_trace(
        go.Scatter(
            x=df["DATE"],
            y=df["DAILY_VACCINATIONS"],

            mode="lines",

            fill="tozeroy",
            fillcolor="rgba(166,229,0,0.12)",

            line=dict(
                color="#A6E500",
                width=0
            ),

            hoverinfo="skip",
            showlegend=False
        )
    )

    # ---------------------------------------------------------
    # Trend Line
    # ---------------------------------------------------------
    fig.add_trace(
        go.Scatter(
            x=df["DATE"],
            y=df["DAILY_VACCINATIONS"],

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
            "Daily Vaccinations: <b>%{y:,.0f}</b>"
            "<extra></extra>",

            showlegend=False
        )
    )

    # ---------------------------------------------------------
    # Latest Point
    # ---------------------------------------------------------
    fig.add_trace(
        go.Scatter(
            x=[df.iloc[-1]["DATE"]],
            y=[df.iloc[-1]["DAILY_VACCINATIONS"]],

            mode="markers",

            marker=dict(
                size=12,
                color="#A6E500",
                line=dict(
                    color="white",
                    width=3
                )
            ),

            hoverinfo="skip",
            showlegend=False
        )
    )

    # ---------------------------------------------------------
    # Peak Annotation
    # ---------------------------------------------------------
    fig.add_annotation(
        x=peak["DATE"],
        y=peak["DAILY_VACCINATIONS"],
        text=f"Peak<br>{peak['DAILY_VACCINATIONS']:,.0f}",
        showarrow=True,
        arrowhead=2,
        ax=35,
        ay=-35,
        bgcolor="#1B1B1B",
        bordercolor="#A6E500",
        borderwidth=1,
        font=dict(color="white", size=10)
    )

    fig.update_layout(

        title=None,

        xaxis_title=None,
        yaxis_title="Daily Vaccinations",

        hovermode="x unified",

        margin=dict(
            t=25,
            l=20,
            r=20,
            b=20
        ),

        xaxis=dict(
            showgrid=False
        ),

        yaxis=dict(
            showgrid=True,
            gridcolor="rgba(255,255,255,0.08)",
            zeroline=False
        )

    )

    apply_chart_theme(fig)

    return dashboard_graph(fig)# ==========================================================
# VACCINATION COMPARISON
# ==========================================================

def create_vaccination_comparison_chart():

    df = get_vaccination_comparison().sort_values("DATE")

    fig = go.Figure()

    # ---------------------------------------------------------
    # People Vaccinated
    # ---------------------------------------------------------
    fig.add_trace(
        go.Scatter(
            x=df["DATE"],
            y=df["PEOPLE_VACCINATED"],

            mode="lines+markers",

            name="People Vaccinated",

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
            "People Vaccinated: <b>%{y:,.0f}</b>"
            "<extra></extra>"
        )
    )

    # ---------------------------------------------------------
    # Fully Vaccinated
    # ---------------------------------------------------------
    fig.add_trace(
        go.Scatter(
            x=df["DATE"],
            y=df["PEOPLE_FULLY_VACCINATED"],

            mode="lines+markers",

            name="Fully Vaccinated",

            line=dict(
                color="#7FC700",
                width=3,
                dash="dash",
                shape="spline"
            ),

            marker=dict(
                size=6,
                color="#7FC700",
                line=dict(
                    color="white",
                    width=1.5
                )
            ),

            hovertemplate=
            "<b>%{x}</b><br>"
            "Fully Vaccinated: <b>%{y:,.0f}</b>"
            "<extra></extra>"
        )
    )




    # ==========================================================
# VACCINATION COMPARISON
# ==========================================================

def create_vaccination_comparison_chart():

    df = get_vaccination_comparison().sort_values("DATE")

    fig = go.Figure()

    # ======================================================
    # People Vaccinated
    # ======================================================
    fig.add_trace(
        go.Scatter(
            x=df["DATE"],
            y=df["PEOPLE_VACCINATED"],
            mode="lines+markers",
            name="People Vaccinated",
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
            "People Vaccinated: <b>%{y:,.0f}</b>"
            "<extra></extra>"
        )
    )

    # ======================================================
    # Fully Vaccinated
    # ======================================================
    fig.add_trace(
        go.Scatter(
            x=df["DATE"],
            y=df["PEOPLE_FULLY_VACCINATED"],
            mode="lines+markers",
            name="Fully Vaccinated",
            line=dict(
                color="#4FC3F7",
                width=3,
                dash="dash",
                shape="spline"
            ),
            marker=dict(
                size=7,
                color="#4FC3F7",
                line=dict(
                    color="white",
                    width=1.5
                )
            ),
            hovertemplate=
            "<b>%{x}</b><br>"
            "Fully Vaccinated: <b>%{y:,.0f}</b>"
            "<extra></extra>"
        )
    )

    # ======================================================
    # Latest Value Labels
    # ======================================================
    fig.add_annotation(
        x=df.iloc[-1]["DATE"],
        y=df.iloc[-1]["PEOPLE_VACCINATED"],
        text=f"{df.iloc[-1]['PEOPLE_VACCINATED']:,.0f}",
        showarrow=False,
        xshift=28,
        font=dict(
            color="#A6E500",
            size=11
        )
    )

    fig.add_annotation(
        x=df.iloc[-1]["DATE"],
        y=df.iloc[-1]["PEOPLE_FULLY_VACCINATED"],
        text=f"{df.iloc[-1]['PEOPLE_FULLY_VACCINATED']:,.0f}",
        showarrow=False,
        xshift=28,
        font=dict(
            color="#4FC3F7",
            size=11
        )
    )

    # ======================================================
    # Peak Annotation (People Vaccinated)
    # ======================================================
    peak = df.loc[df["PEOPLE_VACCINATED"].idxmax()]

    fig.add_annotation(
        x=peak["DATE"],
        y=peak["PEOPLE_VACCINATED"],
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

    # ======================================================
    # Layout
    # ======================================================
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
            title="People",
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
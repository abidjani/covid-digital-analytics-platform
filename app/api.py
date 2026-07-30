from fastapi import APIRouter, HTTPException, Query
from fastapi.encoders import jsonable_encoder

from typing import Optional
from app.services import (
    load_data,
    create_comment,
    get_comments
)

from app.models.comment import CommentCreate
router = APIRouter()


@router.get("/")
def home():
    """Home endpoint."""
    return {
        "message": "COVID Digital Analytics API is running successfully!"
    }


@router.get("/summary")
def summary():
    """Return dataset summary."""
    df = load_data()

    return {
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": list(df.columns)
    }


@router.get("/countries")
def get_countries():
    """Return all available countries."""
    df = load_data()

    countries = sorted(df["COUNTRY"].unique().tolist())

    return {
        "count": len(countries),
        "countries": countries
    }

@router.get("/countries/{country}")
def get_country_data(country: str):
    """Return all records for a specific country."""

    df = load_data()

    country_data = df[
        df["COUNTRY"].astype(str).str.lower() == country.lower()
    ]

    if country_data.empty:
        raise HTTPException(
            status_code=404,
            detail=f"Country '{country}' not found."
        )

    return country_data.to_dict(orient="records")

# fetching years data 
@router.get("/years")
def get_years():
    """Return all available years."""

    df = load_data()

    years = sorted(df["YEAR"].unique().tolist())

    return {
        "count": len(years),
        "years": years
    }
@router.get("/years/{year}")
def get_year_data(year: int):
    """Return all records for a specific year."""

    df = load_data()

    year_data = df[df["YEAR"] == year]

    if year_data.empty:
        raise HTTPException(
            status_code=404,
            detail=f"Year '{year}' not found."
        )

    return year_data.to_dict(orient="records")

@router.get("/analytics")
def get_analytics(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000)
):
    """
    Return analytics data with pagination.
    """

    df = load_data()

    paginated_data = df.iloc[skip:skip + limit]

    return {
        "total_records": len(df),
        "returned_records": len(paginated_data),
        "skip": skip,
        "limit": limit,
        "data": paginated_data.to_dict(orient="records")
    }

@router.get("/kpi")
def get_kpi():
    """Return dashboard KPI metrics."""

    df = load_data()

    return {
        "total_countries": df["COUNTRY"].nunique(),
        "total_years": df["YEAR"].nunique(),
        "total_confirmed": int(df["TOTAL_CONFIRMED"].max()),
        "total_deaths": int(df["TOTAL_DEATHS"].max()),
        "total_recovered": int(df["TOTAL_RECOVERED"].max()),
        "total_active": int(df["TOTAL_ACTIVE"].max()),
        "total_vaccinations": int(df["TOTAL_VACCINATIONS"].max())
    }

@router.get("/analytics/filter")
def filter_analytics(
    country: Optional[str] = None,
    year: Optional[int] = None
):
    """
    Filter analytics data by country and/or year.
    """

    df = load_data()

    if country:
        df = df[
            df["COUNTRY"].astype(str).str.lower() == country.lower()
        ]

    if year:
        df = df[df["YEAR"] == year]

    if df.empty:
        raise HTTPException(
            status_code=404,
            detail="No data found for the given filters."
        )

    return {
        "records": len(df),
        "data": df.to_dict(orient="records")
    }

@router.post("/comments")
def add_comment(comment: CommentCreate):
    """
    Create a new dashboard comment.
    """
    return create_comment(comment)


@router.get("/comments")
def list_comments():
    """
    Return all dashboard comments.
    """
    return get_comments()
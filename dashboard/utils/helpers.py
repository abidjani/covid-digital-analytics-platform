"""
Common helper functions used throughout the dashboard.
"""

import calendar
import numpy as np
import pandas as pd


# =====================================================
# NUMBER FORMATTERS
# =====================================================

def format_number(value):

    if value is None or pd.isna(value):
        return "0"

    value = float(value)

    if value >= 1_000_000_000:
        return f"{value/1_000_000_000:.1f}B"

    if value >= 1_000_000:
        return f"{value/1_000_000:.1f}M"

    if value >= 1_000:
        return f"{value/1_000:.1f}K"

    return f"{value:,.0f}"


def format_integer(value):

    if value is None or pd.isna(value):
        return "0"

    return f"{int(value):,}"


# =====================================================
# PERCENTAGE
# =====================================================

def format_percentage(value):

    if value is None or pd.isna(value):
        return "0%"

    return f"{value:.1f}%"


# =====================================================
# DATE
# =====================================================

def month_name(month):

    return calendar.month_name[int(month)]


def format_period(year, month):

    return f"{calendar.month_name[int(month)]} {int(year)}"


# =====================================================
# SAFE OPERATIONS
# =====================================================

def safe_divide(a, b):

    if b == 0 or b is None:
        return 0

    return a / b


# =====================================================
# DATAFRAME
# =====================================================

def latest_record(df, group_column, sort_columns):

    return (

        df.sort_values(sort_columns)

          .groupby(group_column)

          .tail(1)

    )


# =====================================================
# COLORS
# =====================================================

def trend_color(value):

    if value > 0:
        return "#4CAF50"

    if value < 0:
        return "#EF5350"

    return "#A0A0A0"


# =====================================================
# NULL VALUES
# =====================================================

def replace_null(df):

    return df.replace([np.inf, -np.inf], np.nan).fillna(0)


# =====================================================
# SORTING
# =====================================================

def top_n(df, column, n=10):

    return df.nlargest(n, column)


def bottom_n(df, column, n=10):

    return df.nsmallest(n, column)
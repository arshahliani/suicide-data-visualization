"""
KPI calculation and visualization functions
"""

import pandas as pd
import numpy as np


def calculate_global_kpis(df):
    """Calculate global KPIs."""
    
    kpis = {}
    
    # Total suicides
    kpis['total_suicides'] = int(df['suicides_no'].sum())
    
    # Average suicide rate (per 100K)
    kpis['avg_rate'] = df['suicide_rate'].mean()
    
    # Male/Female ratio
    male_rate = df[df['sex'] == 'male']['suicide_rate'].mean()
    female_rate = df[df['sex'] == 'female']['suicide_rate'].mean()
    kpis['male_female_ratio'] = male_rate / female_rate if female_rate > 0 else 0
    
    # Highest risk age group
    age_rates = df.groupby('age')['suicide_rate'].mean().sort_values(ascending=False)
    kpis['highest_risk_age'] = age_rates.index[0] if len(age_rates) > 0 else 'N/A'
    kpis['highest_risk_age_rate'] = age_rates.iloc[0] if len(age_rates) > 0 else 0
    
    # Countries analyzed
    kpis['countries_count'] = df['country'].nunique()
    
    # Year range
    kpis['year_min'] = int(df['year'].min())
    kpis['year_max'] = int(df['year'].max())
    
    # Trend (comparing first 5 years to last 5 years)
    early_years = df[df['year'] <= kpis['year_min'] + 4]['suicide_rate'].mean()
    recent_years = df[df['year'] >= kpis['year_max'] - 4]['suicide_rate'].mean()
    kpis['trend_direction'] = 'increasing' if recent_years > early_years else 'decreasing'
    kpis['trend_change_pct'] = ((recent_years - early_years) / early_years) * 100 if early_years > 0 else 0
    
    return kpis


def calculate_country_kpis(df, country):
    """Calculate KPIs for a specific country."""
    
    country_df = df[df['country'] == country]
    kpis = {}
    
    if len(country_df) == 0:
        return None
    
    kpis['total_suicides'] = int(country_df['suicides_no'].sum())
    kpis['avg_rate'] = country_df['suicide_rate'].mean()
    kpis['peak_year'] = int(country_df.loc[country_df['suicide_rate'].idxmax(), 'year'])
    kpis['peak_rate'] = country_df['suicide_rate'].max()
    
    # Trend
    years = sorted(country_df['year'].unique())
    if len(years) >= 10:
        early = country_df[country_df['year'].isin(years[:5])]['suicide_rate'].mean()
        recent = country_df[country_df['year'].isin(years[-5:])]['suicide_rate'].mean()
        kpis['trend_change_pct'] = ((recent - early) / early) * 100 if early > 0 else 0
    else:
        kpis['trend_change_pct'] = 0
    
    # Gender gap
    male_rate = country_df[country_df['sex'] == 'male']['suicide_rate'].mean()
    female_rate = country_df[country_df['sex'] == 'female']['suicide_rate'].mean()
    kpis['gender_gap'] = male_rate - female_rate
    kpis['male_female_ratio'] = male_rate / female_rate if female_rate > 0 else 0
    
    # Most vulnerable age
    age_rates = country_df.groupby('age')['suicide_rate'].mean().sort_values(ascending=False)
    kpis['highest_risk_age'] = age_rates.index[0] if len(age_rates) > 0 else 'N/A'
    
    return kpis


def format_number(num, decimals=0):
    """Format number with commas."""
    if decimals == 0:
        return f"{int(num):,}"
    else:
        return f"{num:,.{decimals}f}"


def format_rate(rate):
    """Format suicide rate."""
    return f"{rate:.1f} per 100K"


def format_percentage(pct, include_sign=True):
    """Format percentage."""
    sign = '+' if pct > 0 and include_sign else ''
    return f"{sign}{pct:.1f}%"


def get_comparison_text(value, comparison_value, metric_name=""):
    """Generate comparison text."""
    if value > comparison_value:
        pct_diff = ((value - comparison_value) / comparison_value) * 100
        return f"{format_percentage(pct_diff)} higher than {metric_name}"
    elif value < comparison_value:
        pct_diff = ((comparison_value - value) / comparison_value) * 100
        return f"{format_percentage(pct_diff)} lower than {metric_name}"
    else:
        return f"Same as {metric_name}"

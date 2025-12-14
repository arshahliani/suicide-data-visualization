"""
Comprehensive visualization functions for suicide dataset analysis
Creates multiple chart types with accessibility and ethical considerations
"""

import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from typing import Optional, List


# Colorblind-friendly color palettes
COLORS = {
    'gender_safe': {'male': '#0173B2', 'female': '#DE8F05'},  # Blue/Orange
    'sequential': 'YlOrRd',
    'diverging': 'RdYlBu_r',
    'categorical': px.colors.qualitative.Safe
}


def create_temporal_trend(df: pd.DataFrame, 
                         breakdown_by: Optional[str] = None,
                         title: str = "Suicide Rate Trends Over Time") -> go.Figure:
    """
    Create interactive line chart for temporal trends.
    
    Args:
        df: Cleaned suicide dataset
        breakdown_by: Optional column to break down trends (e.g., 'sex', 'age', 'country')
        title: Chart title
    
    Returns:
        Plotly figure object
    """
    if breakdown_by:
        grouped = df.groupby(['year', breakdown_by]).agg({
            'suicides_no': 'sum',
            'population': 'sum'
        }).reset_index()
    else:
        grouped = df.groupby('year').agg({
            'suicides_no': 'sum',
            'population': 'sum'
        }).reset_index()
    
    grouped['suicide_rate'] = (grouped['suicides_no'] / grouped['population']) * 100000
    
    if breakdown_by:
        fig = px.line(grouped, 
                     x='year', 
                     y='suicide_rate',
                     color=breakdown_by,
                     title=title,
                     labels={'suicide_rate': 'Suicides per 100K Population', 
                            'year': 'Year'},
                     markers=True,
                     color_discrete_sequence=COLORS['categorical'])
    else:
        fig = px.line(grouped, 
                     x='year', 
                     y='suicide_rate',
                     title=title,
                     labels={'suicide_rate': 'Suicides per 100K Population', 
                            'year': 'Year'},
                     markers=True)
        fig.update_traces(line_color='#0173B2')
    
    fig.update_layout(
        hovermode='x unified',
        template='plotly_white',
        font=dict(size=12),
        showlegend=True,
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1)
    )
    
    return fig


def create_demographic_comparison(df: pd.DataFrame) -> go.Figure:
    """
    Create grouped bar chart for demographic analysis (age and gender).
    Uses colorblind-friendly palette.
    
    Args:
        df: Cleaned suicide dataset
    
    Returns:
        Plotly figure object
    """
    demo_data = df.groupby(['age', 'sex']).agg({
        'suicides_no': 'sum',
        'population': 'sum'
    }).reset_index()
    
    demo_data['suicide_rate'] = (demo_data['suicides_no'] / demo_data['population']) * 100000
    
    # Sort by age order if available
    if 'age_order' in df.columns:
        age_map = df[['age', 'age_order']].drop_duplicates().set_index('age')['age_order'].to_dict()
        demo_data['age_order'] = demo_data['age'].map(age_map)
        demo_data = demo_data.sort_values('age_order')
    
    fig = px.bar(demo_data,
                 x='age',
                 y='suicide_rate',
                 color='sex',
                 barmode='group',
                 title='Suicide Rates by Age Group and Gender',
                 labels={'suicide_rate': 'Suicides per 100K Population',
                        'age': 'Age Group',
                        'sex': 'Gender'},
                 color_discrete_map=COLORS['gender_safe'])
    
    fig.update_layout(
        template='plotly_white',
        font=dict(size=12),
        legend=dict(title='Gender', orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1)
    )
    
    return fig


def create_correlation_heatmap(df: pd.DataFrame, 
                               figsize: tuple = (10, 8)) -> plt.Figure:
    """
    Create correlation heatmap for numeric variables.
    Uses diverging colormap suitable for correlations.
    
    Args:
        df: Cleaned suicide dataset
        figsize: Figure size (width, height)
    
    Returns:
        Matplotlib figure object
    """
    # Select numeric columns
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    # Remove identifier columns
    exclude_cols = ['age_order', 'is_outlier']
    numeric_cols = [col for col in numeric_cols if col not in exclude_cols]
    
    # Limit to key columns
    key_cols = []
    for col in numeric_cols:
        if any(x in col.lower() for x in ['year', 'suicide', 'population', 'gdp', 'hdi', 'rate']):
            key_cols.append(col)
    
    # Calculate correlation matrix
    corr_matrix = df[key_cols].corr()
    
    # Create heatmap
    fig, ax = plt.subplots(figsize=figsize)
    
    # Use seaborn with colorblind-friendly diverging palette
    sns.heatmap(corr_matrix, 
                annot=True, 
                fmt='.2f', 
                cmap='RdBu_r',
                center=0,
                square=True,
                linewidths=1,
                cbar_kws={"shrink": 0.8},
                vmin=-1,
                vmax=1,
                ax=ax)
    
    plt.title('Correlation Matrix of Key Variables', 
              fontsize=14, fontweight='bold', pad=20)
    plt.xticks(rotation=45, ha='right')
    plt.yticks(rotation=0)
    plt.tight_layout()
    
    return fig


def create_geographic_map(df: pd.DataFrame, 
                         year: Optional[int] = None,
                         metric: str = 'suicide_rate') -> go.Figure:
    """
    Create choropleth map of suicide rates by country.
    
    Args:
        df: Cleaned suicide dataset
        year: Optional specific year to display
        metric: Metric to display ('suicide_rate' or 'suicides_no')
    
    Returns:
        Plotly figure object
    """
    # Filter by year if specified
    if year:
        df_filtered = df[df['year'] == year].copy()
        title = f'Global Suicide Rates in {year}'
    else:
        df_filtered = df.copy()
        title = 'Global Suicide Rates (Overall Average)'
    
    # Aggregate by country
    country_data = df_filtered.groupby('country').agg({
        'suicides_no': 'sum',
        'population': 'sum'
    }).reset_index()
    
    country_data['suicide_rate'] = (country_data['suicides_no'] / 
                                    country_data['population']) * 100000
    
    # Create choropleth map
    fig = px.choropleth(country_data,
                        locations='country',
                        locationmode='country names',
                        color='suicide_rate',
                        hover_name='country',
                        hover_data={
                            'suicide_rate': ':.2f',
                            'suicides_no': ':,',
                            'country': False
                        },
                        color_continuous_scale='YlOrRd',
                        title=title,
                        labels={'suicide_rate': 'Rate per 100K'})
    
    fig.update_layout(
        geo=dict(
            showframe=False, 
            showcoastlines=True,
            projection_type='natural earth'
        ),
        template='plotly_white',
        font=dict(size=12)
    )
    
    return fig


def create_distribution_boxplot(df: pd.DataFrame, 
                                category: str = 'age',
                                show_outliers: bool = True) -> go.Figure:
    """
    Create box plot to show distribution by category.
    
    Args:
        df: Cleaned suicide dataset
        category: Category to group by ('age', 'sex', 'decade')
        show_outliers: Whether to show outlier points
    
    Returns:
        Plotly figure object
    """
    # Calculate rate if not exists
    if 'suicide_rate' not in df.columns:
        df = df.copy()
        df['suicide_rate'] = (df['suicides_no'] / df['population']) * 100000
    
    # Sort by age order if applicable
    if category == 'age' and 'age_order' in df.columns:
        df = df.sort_values('age_order')
    
    fig = px.box(df,
                 x=category,
                 y='suicide_rate',
                 color=category,
                 title=f'Suicide Rate Distribution by {category.replace("_", " ").title()}',
                 labels={'suicide_rate': 'Suicides per 100K Population',
                        category: category.replace('_', ' ').title()},
                 points='outliers' if show_outliers else False,
                 color_discrete_sequence=COLORS['categorical'])
    
    fig.update_layout(
        showlegend=False, 
        template='plotly_white',
        font=dict(size=12)
    )
    
    return fig


def create_economic_scatter(df: pd.DataFrame) -> go.Figure:
    """
    Create scatter plot showing relationship between GDP and suicide rate.
    Uses color to show HDI, size for population.
    
    Args:
        df: Cleaned suicide dataset
    
    Returns:
        Plotly figure object
    """
    # Find GDP and HDI columns
    gdp_col = next((col for col in df.columns if 'gdp' in col.lower()), None)
    hdi_col = next((col for col in df.columns if 'hdi' in col.lower()), None)
    
    if not gdp_col:
        raise ValueError("No GDP column found in dataset")
    
    # Aggregate by country and year
    agg_data = df.groupby(['country', 'year']).agg({
        'suicides_no': 'sum',
        'population': 'sum',
        gdp_col: 'mean',
        **({hdi_col: 'mean'} if hdi_col else {})
    }).reset_index()
    
    agg_data['suicide_rate'] = (agg_data['suicides_no'] / 
                                agg_data['population']) * 100000
    
    # Remove outliers for better visualization
    agg_data = agg_data[agg_data[gdp_col] < agg_data[gdp_col].quantile(0.99)]
    
    # Create scatter plot
    if hdi_col and agg_data[hdi_col].notna().sum() > 0:
        fig = px.scatter(agg_data,
                        x=gdp_col,
                        y='suicide_rate',
                        color=hdi_col,
                        size='population',
                        hover_data=['country', 'year'],
                        title='Relationship Between GDP and Suicide Rate',
                        labels={gdp_col: 'GDP per Capita ($)',
                               'suicide_rate': 'Suicides per 100K',
                               hdi_col: 'Human Development Index'},
                        trendline='lowess',
                        color_continuous_scale='Viridis')
    else:
        fig = px.scatter(agg_data,
                        x=gdp_col,
                        y='suicide_rate',
                        size='population',
                        hover_data=['country', 'year'],
                        title='Relationship Between GDP and Suicide Rate',
                        labels={gdp_col: 'GDP per Capita ($)',
                               'suicide_rate': 'Suicides per 100K'},
                        opacity=0.7)
        fig.update_traces(marker_color='#0173B2')
    
    fig.update_layout(template='plotly_white', font=dict(size=12))
    
    return fig


def create_top_countries_chart(df: pd.DataFrame, 
                               top_n: int = 10,
                               metric: str = 'rate') -> go.Figure:
    """
    Create horizontal bar chart of top N countries by suicide rate or total.
    
    Args:
        df: Cleaned suicide dataset
        top_n: Number of top countries to show
        metric: 'rate' for suicide rate or 'total' for total suicides
    
    Returns:
        Plotly figure object
    """
    country_stats = df.groupby('country').agg({
        'suicides_no': 'sum',
        'population': 'sum'
    }).reset_index()
    
    country_stats['suicide_rate'] = (country_stats['suicides_no'] / 
                                     country_stats['population']) * 100000
    
    if metric == 'rate':
        country_stats = country_stats.nlargest(top_n, 'suicide_rate')
        y_col = 'suicide_rate'
        title = f'Top {top_n} Countries by Suicide Rate'
        x_label = 'Suicides per 100K Population'
    else:
        country_stats = country_stats.nlargest(top_n, 'suicides_no')
        y_col = 'suicides_no'
        title = f'Top {top_n} Countries by Total Suicides'
        x_label = 'Total Suicides'
    
    country_stats = country_stats.sort_values(y_col)
    
    fig = px.bar(country_stats,
                 y='country',
                 x=y_col,
                 orientation='h',
                 title=title,
                 labels={y_col: x_label, 'country': 'Country'},
                 color=y_col,
                 color_continuous_scale='YlOrRd')
    
    fig.update_layout(
        template='plotly_white',
        font=dict(size=12),
        showlegend=False,
        yaxis={'categoryorder': 'total ascending'}
    )
    
    return fig

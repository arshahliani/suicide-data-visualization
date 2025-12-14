"""
Shared filter components and data filtering functions
"""

import streamlit as st
import pandas as pd


def create_global_filters(df):
    """Create global filter components in sidebar."""
    
    st.sidebar.header("🎯 Global Filters")
    
    # Year range slider
    min_year = int(df['year'].min())
    max_year = int(df['year'].max())
    
    year_range = st.sidebar.slider(
        "📅 Year Range",
        min_value=min_year,
        max_value=max_year,
        value=(min_year, max_year),
        help="Filter data by year range"
    )
    
    # Country selection
    st.sidebar.subheader("🌍 Countries")
    country_selection_mode = st.sidebar.radio(
        "Selection Mode",
        ["All Countries", "Specific Countries", "Top N"],
        help="Choose how to select countries"
    )
    
    selected_countries = []
    if country_selection_mode == "Specific Countries":
        countries = sorted(df['country'].unique())
        selected_countries = st.sidebar.multiselect(
            "Select Countries",
            countries,
            default=[],
            help="Search and select countries"
        )
    elif country_selection_mode == "Top N":
        top_n = st.sidebar.slider(
            "Number of Top Countries",
            min_value=5,
            max_value=50,
            value=10,
            step=5
        )
        # Get top countries by average suicide rate
        top_countries = (df.groupby('country')['suicide_rate']
                        .mean()
                        .nlargest(top_n)
                        .index.tolist())
        selected_countries = top_countries
    
    # Gender filter
    st.sidebar.subheader("⚧ Gender")
    gender = st.sidebar.radio(
        "Select Gender",
        ["All", "male", "female"],
        help="Filter by gender"
    )
    
    # Age group filter
    st.sidebar.subheader("👥 Age Groups")
    all_ages = sorted(df['age'].unique())
    selected_ages = st.sidebar.multiselect(
        "Select Age Groups",
        all_ages,
        default=all_ages,
        help="Select one or more age groups"
    )
    
    st.sidebar.markdown("---")
    
    return {
        'year_range': year_range,
        'countries': selected_countries if selected_countries else None,
        'gender': gender,
        'ages': selected_ages,
        'country_mode': country_selection_mode
    }


def apply_filters(df, filters):
    """Apply filters to dataframe."""
    
    filtered_df = df.copy()
    
    # Year filter
    filtered_df = filtered_df[
        (filtered_df['year'] >= filters['year_range'][0]) &
        (filtered_df['year'] <= filters['year_range'][1])
    ]
    
    # Country filter
    if filters['countries']:
        filtered_df = filtered_df[filtered_df['country'].isin(filters['countries'])]
    
    # Gender filter
    if filters['gender'] != 'All':
        filtered_df = filtered_df[filtered_df['sex'] == filters['gender']]
    
    # Age filter
    if filters['ages']:
        filtered_df = filtered_df[filtered_df['age'].isin(filters['ages'])]
    
    return filtered_df


def show_filter_summary(filters, df_original, df_filtered):
    """Display summary of applied filters."""
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Years",
            f"{filters['year_range'][0]}-{filters['year_range'][1]}",
            f"{filters['year_range'][1] - filters['year_range'][0] + 1} years"
        )
    
    with col2:
        if filters['countries']:
            st.metric("Countries", len(filters['countries']))
        else:
            st.metric("Countries", "All", f"{df_filtered['country'].nunique()} total")
    
    with col3:
        st.metric("Gender", filters['gender'])
    
    with col4:
        st.metric("Age Groups", len(filters['ages']))
    
    # Data reduction info
    reduction = (1 - len(df_filtered) / len(df_original)) * 100
    st.info(f"📊 Showing {len(df_filtered):,} of {len(df_original):,} records ({reduction:.1f}% filtered out)")

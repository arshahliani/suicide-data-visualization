"""
Distribution Analysis Page
Analyzes distribution patterns and outliers using box plots
"""

import streamlit as st
import pandas as pd
import sys
from pathlib import Path

import sys
sys.path.append('src')

from utils.custom_css import apply_custom_css
from utils.enterprise_ui import (
    inject_enterprise_css,
    create_page_header,
    create_kpi_card,
    create_footer,
    create_sidebar_logo,
    create_section_divider,
    get_plotly_theme
)


from visualization.charts import create_distribution_boxplot
import plotly.express as px

st.set_page_config(
    page_title="Distribution Analysis",
    page_icon="📊",
    layout="wide"
)

# Apply custom CSS first
apply_custom_css()

from visualization.charts import create_distribution_boxplot
from utils.filters import create_global_filters, apply_filters
from utils.enterprise_ui import create_page_header
import plotly.express as px

@st.cache_data
def load_data():
    return pd.read_csv('data/processed/suicide_cleaned.csv')

df = load_data()

if 'suicide_rate' not in df.columns:
    df['suicide_rate'] = (df['suicides_no'] / df['population']) * 100000

# Add decade column if missing
if 'decade' not in df.columns and 'year' in df.columns:
    df['decade'] = (df['year'] // 10) * 10
    df['decade'] = df['decade'].astype(str) + 's'

# Sidebar filters
st.sidebar.markdown("### 🎯 Filters")
filters = create_global_filters(df)
df = apply_filters(df, filters)
st.sidebar.success(f"✓ **{len(df):,}** records selected")

create_page_header(
    title="Distribution & Outlier Analysis",
    subtitle="Explore the distribution of suicide rates across different categories"
)

st.markdown("---")

# Category selection
col_select1, col_select2 = st.columns([3, 1])

with col_select2:
    category = st.selectbox(
        "Analyze distribution by:",
        ["age", "sex", "decade"],
        format_func=lambda x: x.replace('_', ' ').title()
)
    
    show_outliers = st.checkbox("Show outlier points", value=True)

with col_select1:
    st.markdown(f"### Distribution by {category.replace('_', ' ').title()}")

# Create box plot
try:
    fig_box = create_distribution_boxplot(df, category=category, show_outliers=show_outliers)
    st.plotly_chart(fig_box, use_container_width=True)
except Exception as e:
    st.error(f"Error creating box plot: {e}")

st.markdown("---")

# Statistical Summary
st.markdown("## 📊 Statistical Summary")

summary_stats = df.groupby(category)['suicide_rate'].describe().round(2)
st.dataframe(summary_stats, use_container_width=True)

st.markdown("---")

# Outlier Analysis
st.markdown("## 🔍 Outlier Analysis")

if 'is_outlier' in df.columns:
    total_records = len(df)
    outliers = df[df['is_outlier'] == True]
    outlier_count = len(outliers)
    outlier_pct = (outlier_count / total_records) * 100
    
    col_out1, col_out2, col_out3 = st.columns(3)
    
    with col_out1:
        st.metric("Total Outliers", f"{outlier_count:,}")
    
    with col_out2:
        st.metric("Percentage", f"{outlier_pct:.2f}%")
    
    with col_out3:
        st.metric("Total Records", f"{total_records:,}")
    
    st.markdown("### Outlier Records")
    st.info("Outliers are identified using the IQR (Interquartile Range) method with 3×IQR threshold")
    
    if outlier_count > 0:
        outliers_display = outliers.sort_values('suicide_rate', ascending=False)[
            ['country', 'year', 'age', 'sex', 'suicide_rate', 'suicides_no', 'population']
        ].head(20)
        st.dataframe(outliers_display, use_container_width=True)
    else:
        st.success("No outliers detected in the current dataset!")
else:
    st.warning("Outlier information not available. Please run the data cleaning pipeline.")

st.markdown("---")

# Distribution Comparison
st.markdown("## 📈 Distribution Comparisons")

col_comp1, col_comp2 = st.columns(2)

with col_comp1:
    st.markdown("### Histogram - Overall Distribution")
    fig_hist = px.histogram(
        df,
        x='suicide_rate',
        nbins=50,
        title='Distribution of Suicide Rates',
        labels={'suicide_rate': 'Suicide Rate (per 100K)'},
        color_discrete_sequence=['#0173B2']
    )
    fig_hist.update_layout(template='plotly_white', showlegend=False)
    st.plotly_chart(fig_hist, use_container_width=True)

with col_comp2:
    st.markdown("### Violin Plot by Gender")
    fig_violin = px.violin(
        df,
        y='suicide_rate',
        x='sex',
        box=True,
        points='outliers',
        title='Suicide Rate Distribution by Gender',
        labels={'suicide_rate': 'Suicide Rate (per 100K)', 'sex': 'Gender'},
        color='sex',
        color_discrete_map={'male': '#0173B2', 'female': '#DE8F05'}
    )
    fig_violin.update_layout(template='plotly_white')
    st.plotly_chart(fig_violin, use_container_width=True)

st.markdown("---")

# Interpretation Guide
with st.expander("📖 How to Interpret Box Plots"):
    st.markdown("""
    ### Understanding Box Plots
    
    Box plots (also called box-and-whisker plots) show the distribution of data:
    
    - **Box**: Contains the middle 50% of the data (from 25th to 75th percentile)
    - **Line in box**: Median (50th percentile) - the middle value
    - **Whiskers**: Extend to show the range of most data points
    - **Dots beyond whiskers**: Outliers - unusual values that fall outside the normal range
    
    ### What to Look For:
    
    1. **Central Tendency**: Where is the median line? Higher or lower?
    2. **Spread**: How tall is the box? Taller means more variation
    3. **Skewness**: Is the median closer to top or bottom of box?
    4. **Outliers**: Are there many extreme values?
    5. **Comparisons**: How do different groups compare?
    
    ### Interpreting Outliers:
    
    Outliers can indicate:
    - Data collection errors (need verification)
    - Unusual but real events (crisis periods, specific incidents)
    - Special cases worth investigating
    - Natural variation in the data
    
    **Important**: Don't automatically discard outliers - they may contain valuable information!
    """)

# Footer
create_footer()

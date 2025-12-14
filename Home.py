"""
🌍 Global Suicide Analysis Dashboard - Enterprise Edition
Professional multi-page dashboard with enterprise-grade UI/UX
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sys

# Add src to path
sys.path.append('src')

from utils.custom_css import apply_custom_css
from utils.enterprise_ui import (
    inject_enterprise_css,
    create_page_header,
    create_kpi_card,
    create_footer,
    create_section_divider,
    get_plotly_theme,
    ACCENT_COLORS,
    CHART_COLORS
)
from utils.filters import create_global_filters, apply_filters
from utils.kpis import calculate_global_kpis, format_number, format_rate, format_percentage

# ============================================
# PAGE CONFIG
# ============================================

st.set_page_config(
    page_title="Global Suicide Analysis",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom CSS FIRST to fix all UI issues
apply_custom_css()

# Apply enterprise CSS
inject_enterprise_css()

# ============================================
# DATA LOADING
# ============================================

@st.cache_data
def load_data():
    """Load cleaned dataset."""
    try:
        df = pd.read_csv('data/processed/suicide_cleaned.csv')
        if 'suicide_rate' not in df.columns:
            df['suicide_rate'] = (df['suicides_no'] / df['population']) * 100000
        return df
    except FileNotFoundError:
        st.error("❌ Cleaned dataset not found. Please run the cleaning pipeline first.")
        st.stop()

df = load_data()

# ============================================
# SIDEBAR
# ============================================

# Filters
filters = create_global_filters(df)
df_filtered = apply_filters(df, filters)

# ============================================
# MAIN CONTENT
# ============================================

# Page Header with attractive design
create_page_header(
    title="Dashboard",
    subtitle="Comprehensive suicide analysis from 1985-2016 • Global insights and trends"
)

# Introduction Section
st.markdown("""
<div style='
    background: white;
    border-left: 4px solid #06b6d4;
    padding: 24px;
    border-radius: 12px;
    margin: 24px 0;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.08);
'>
    <h2 style='margin-top: 0; color: #0f172a; font-size: 24px; font-weight: 700;'>Understanding Global Suicide Patterns</h2>
    <p style='margin: 16px 0 0 0; font-size: 16px; line-height: 1.7; color: #475569;'>
        This comprehensive dashboard analyzes suicide data from <strong>over 100 countries</strong> spanning <strong>three decades (1985-2016)</strong>. 
        Through interactive visualizations and statistical analysis, we explore patterns across demographics, economics, and geography 
        to better understand this critical public health challenge.
    </p>
    <p style='margin: 12px 0 0 0; font-size: 16px; line-height: 1.7; color: #475569;'>
        Use the sidebar filters to explore specific countries, time periods, age groups, and genders. Navigate through different 
        analysis pages to discover economic correlations, demographic trends, and regional insights.
    </p>
</div>
""", unsafe_allow_html=True)

# Calculate KPIs
kpis = calculate_global_kpis(df_filtered)

# KPI Cards
create_section_divider("📊 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(create_kpi_card(
        label="Total Suicides",
        value=format_number(kpis['total_suicides']),
        delta=f"{kpis['year_min']}-{kpis['year_max']}",
        icon="📊"
    ), unsafe_allow_html=True)

with col2:
    st.markdown(create_kpi_card(
        label="Average Rate",
        value=format_rate(kpis['avg_rate']),
        delta=f"{kpis['year_min']}-{kpis['year_max']}",
        icon="📈"
    ), unsafe_allow_html=True)

with col3:
    st.markdown(create_kpi_card(
        label="Male/Female Ratio",
        value=f"{kpis['male_female_ratio']:.1f}x",
        delta="Males higher",
        icon="⚧"
    ), unsafe_allow_html=True)

with col4:
    st.markdown(create_kpi_card(
        label="Countries Analyzed",
        value=format_number(kpis['countries_count']),
        delta="Global data",
        icon="🌍"
    ), unsafe_allow_html=True)

# Main Content Tabs
create_section_divider("📊 Analysis")

tab1, tab2, tab3, tab4 = st.tabs(["📈 Trends", "🌍 Geography", "👥 Demographics", "💡 Insights"])

with tab1:
    st.markdown("### Global Suicide Rate Trends")
    
    # Yearly aggregation
    yearly_data = df_filtered.groupby('year').agg({
        'suicides_no': 'sum',
        'population': 'sum'
    }).reset_index()
    yearly_data['suicide_rate'] = (yearly_data['suicides_no'] / yearly_data['population']) * 100000
    
    # Line chart
    fig_trend = px.line(
        yearly_data,
        x='year',
        y='suicide_rate',
        title='Global Suicide Rate Over Time',
        labels={'suicide_rate': 'Rate per 100K', 'year': 'Year'},
        markers=True
    )
    
    fig_trend.update_traces(
        line=dict(color='#06b6d4', width=3),
        marker=dict(size=6)
    )
    
    fig_trend.update_layout(**get_plotly_theme()['layout'])
    fig_trend.update_layout(height=400)
    
    st.plotly_chart(fig_trend, use_container_width=True)
    
    # Gender breakdown
    st.markdown("### Gender Breakdown Over Time")
    
    gender_yearly = df_filtered.groupby(['year', 'sex']).agg({
        'suicides_no': 'sum',
        'population': 'sum'
    }).reset_index()
    gender_yearly['suicide_rate'] = (gender_yearly['suicides_no'] / gender_yearly['population']) * 100000
    
    fig_gender = px.line(
        gender_yearly,
        x='year',
        y='suicide_rate',
        color='sex',
        title='Suicide Rates by Gender',
        labels={'suicide_rate': 'Rate per 100K', 'year': 'Year'},
        markers=True,
        color_discrete_map={'male': '#0e7490', 'female': '#f59e0b'}
    )
    
    fig_gender.update_layout(**get_plotly_theme()['layout'])
    fig_gender.update_layout(height=400)
    
    st.plotly_chart(fig_gender, use_container_width=True)

with tab2:
    st.markdown("### Geographic Analysis")
    
    # Top 10 countries
    country_data = df_filtered.groupby('country').agg({
        'suicides_no': 'sum',
        'population': 'sum'
    }).reset_index()
    country_data['suicide_rate'] = (country_data['suicides_no'] / country_data['population']) * 100000
    
    top_10 = country_data.nlargest(10, 'suicide_rate').sort_values('suicide_rate', ascending=True)
    
    fig_top10 = px.bar(
        top_10,
        x='suicide_rate',
        y='country',
        orientation='h',
        title='Top 10 Countries by Suicide Rate',
        labels={'suicide_rate': 'Rate per 100K', 'country': 'Country'},
        color='suicide_rate',
        color_continuous_scale='Reds'
    )
    
    fig_top10.update_layout(**get_plotly_theme()['layout'])
    fig_top10.update_layout(height=400, showlegend=False)
    
    st.plotly_chart(fig_top10, use_container_width=True)
    
    # Map
    st.markdown("### Global Distribution")
    
    fig_map = px.choropleth(
        country_data,
        locations='country',
        locationmode='country names',
        color='suicide_rate',
        hover_name='country',
        color_continuous_scale='Reds',
        labels={'suicide_rate': 'Rate per 100K'},
        title='Suicide Rates by Country'
    )
    
    fig_map.update_layout(**get_plotly_theme()['layout'])
    fig_map.update_layout(height=500)
    
    st.plotly_chart(fig_map, use_container_width=True)

with tab3:
    st.markdown("### Age Group Analysis")
    
    # Age distribution
    age_data = df_filtered.groupby('age')['suicide_rate'].mean().reset_index().sort_values('suicide_rate', ascending=False)
    
    fig_age = px.bar(
        age_data,
        x='age',
        y='suicide_rate',
        title='Average Suicide Rate by Age Group',
        labels={'suicide_rate': 'Rate per 100K', 'age': 'Age Group'},
        color='suicide_rate',
        color_continuous_scale='Blues'
    )
    
    fig_age.update_layout(**get_plotly_theme()['layout'])
    fig_age.update_layout(height=400, showlegend=False)
    
    st.plotly_chart(fig_age, use_container_width=True)
    
    # Age-Gender Heatmap
    st.markdown("### Age-Gender Distribution")
    
    heatmap_data = df_filtered.pivot_table(
        values='suicide_rate',
        index='age',
        columns='sex',
        aggfunc='mean'
    )
    
    fig_heatmap = go.Figure(data=go.Heatmap(
        z=heatmap_data.values,
        x=['Female', 'Male'],
        y=heatmap_data.index,
        colorscale='Teal',
        text=heatmap_data.values.round(1),
        texttemplate='%{text}',
        colorbar=dict(title="Rate")
    ))
    
    fig_heatmap.update_layout(**get_plotly_theme()['layout'])
    fig_heatmap.update_layout(
        title="Average Suicide Rate by Age Group and Gender",
        xaxis_title="Gender",
        yaxis_title="Age Group",
        height=450
    )
    
    st.plotly_chart(fig_heatmap, use_container_width=True)

with tab4:
    st.markdown("### Key Insights")
    
    col_i1, col_i2 = st.columns(2)
    
    with col_i1:
        st.info(f"""
        **📊 Scope of Analysis**
        - **{format_number(kpis['total_suicides'])}** total suicides recorded
        - **{kpis['countries_count']}** countries analyzed
        - **{kpis['year_max'] - kpis['year_min'] + 1}** years of data (19 85-2016)
        - Average rate: **{format_rate(kpis['avg_rate'])}**
        """)
        
        st.success(f"""
        **👥 Demographic Patterns**
        - Males have **{kpis['male_female_ratio']:.1f}x** higher rates than females
        - Highest risk age group: **{kpis['highest_risk_age']}** ({format_rate(kpis['highest_risk_age_rate'])})
        - Data span: **{kpis['year_min']}-{kpis['year_max']}** ({kpis['year_max'] - kpis['year_min'] + 1} years)
        """)
    
    with col_i2:
        trend_emoji = "📉" if kpis['trend_direction'] == 'decreasing' else "📈"
        trend_color = "success" if kpis['trend_direction'] == 'decreasing' else "warning"
        
        if trend_color == "success":
            st.success(f"""
            **{trend_emoji} Overall Trend**
            - Global rates are **{kpis['trend_direction']}**
            - Change of **{abs(kpis['trend_change_pct']):.1f}%** from start to end
            - This represents a positive development
            """)
        else:
            st.warning(f"""
            **{trend_emoji} Overall Trend**
            - Global rates are **{kpis['trend_direction']}**
            - Change of **{abs(kpis['trend_change_pct']):.1f}%** from start to end
            - Continued attention needed
            """)
        
        st.info("""
        **🎯 Next Steps**
        - Explore economic factors in the **Economic Factors** page
        - Analyze distributions in the **Distribution Analysis** page
        - Deep dive demographics in the **Demographics** page
        """)

st.markdown("---")

# Content Warning at Bottom
st.markdown("""
<div style='
    background: #FFF3CD;
    border-left: 4px solid #F59E0B;
    padding: 24px;
    border-radius: 12px;
    margin: 32px 0 24px 0;
    box-shadow: 0 2px 8px rgba(245, 158, 11, 0.1);
'>
    <h3 style='margin: 0 0 16px 0; color: #92400e; font-size: 20px; font-weight: 700;'>⚠️ Content Warning & Crisis Resources</h3>
    <p style='margin: 0 0 12px 0; font-size: 16px; line-height: 1.6; color: #78350f;'>
        This dashboard contains sensitive data about suicide. If you or someone you know is struggling with suicidal thoughts, 
        please reach out for help immediately. You are not alone, and support is available 24/7.
    </p>
    <div style='background: white; padding: 16px; border-radius: 8px; margin-top: 16px;'>
        <p style='margin: 0 0 12px 0; font-size: 16px; font-weight: 700; color: #0f172a;'>🆘 Crisis Resources:</p>
        <ul style='margin: 0; padding-left: 24px; font-size: 15px; line-height: 1.8; color: #334155;'>
            <li><strong>National Suicide Prevention Lifeline (US):</strong> <strong style='color: #dc2626; font-size: 17px;'>988</strong></li>
            <li><strong>International:</strong> <a href='https://findahelpline.com' target='_blank' style='color: #0e7490; font-weight: 600;'>findahelpline.com</a></li>
            <li><strong>Crisis Text Line:</strong> Text <strong>HOME</strong> to <strong>741741</strong></li>
            <li><strong>International Association for Suicide Prevention:</strong> <a href='https://www.iasp.info/resources/Crisis_Centres/' target='_blank' style='color: #0e7490; font-weight: 600;'>Crisis Centers Directory</a></li>
        </ul>
    </div>
    <p style='margin: 16px 0 0 0; font-size: 14px; line-height: 1.6; color: #78350f; font-style: italic;'>
        💚 Remember: Suicide is preventable. Recovery is possible. Help is available.
    </p>
</div>
""", unsafe_allow_html=True)

# Footer
create_footer()

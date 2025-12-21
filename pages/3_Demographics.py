"""
👥 Demographics Analysis
Age, Gender, and Generation Insights
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import sys

import sys
sys.path.append('src')

from utils.custom_css import apply_custom_css
from utils.theme import GENDER_COLORS
from utils.enterprise_ui import (
    inject_enterprise_css,
    create_page_header,
    create_kpi_card,
    create_footer,
    create_sidebar_logo,
    create_section_divider,
    get_plotly_theme,
    render_scrollable_chart
)


from utils.theme import THEME_COLORS, GENDER_COLORS, get_theme_css
from utils.filters import create_global_filters, apply_filters

st.set_page_config(
    page_title="Demographics Analysis",
    page_icon="👥",
    layout="wide"
)

# Apply custom CSS first
apply_custom_css()

st.markdown(get_theme_css(False), unsafe_allow_html=True)

@st.cache_data
def load_data():
    df = pd.read_csv('data/processed/suicide_cleaned.csv')
    if 'suicide_rate' not in df.columns:
        df['suicide_rate'] = (df['suicides_no'] / df['population']) * 100000
    return df

df = load_data()

# Header
# Header
create_page_header(
    title="Demographic Analysis",
    subtitle="Understanding Age, Gender, and Generation Patterns"
)

# Filters

st.sidebar.title("🎯 Filters")
filters = create_global_filters(df)
df_filtered = apply_filters(df, filters)

st.sidebar.info(f"📊 {len(df_filtered):,} records")

st.markdown("---")

# =====================================
# AGE GROUP ANALYSIS
# =====================================

st.markdown("## 📊 Age Group Analysis")

# Age distribution
age_data = df_filtered.groupby('age').agg({
    'suicides_no': 'sum',
    'suicide_rate': 'mean'
}).reset_index().sort_values('suicide_rate', ascending=False)

col1, col2 = st.columns(2)

with col1:
    # Bar chart
    fig_age_bar = px.bar(
        age_data,
        x='age',
        y='suicide_rate',
        title="Average Suicide Rate by Age Group",
        labels={'suicide_rate': 'Rate per 100K', 'age': 'Age Group'},
        color='suicide_rate',
        color_continuous_scale='Reds',
        text='suicide_rate'
    )
    fig_age_bar.update_traces(texttemplate='%{text:.1f}', textposition='outside')
    fig_age_bar.update_layout(
        height=400, 
        width=700,
        template='plotly_white',
        font=dict(color='black')  # FORCE BLACK TEXT
    )
    render_scrollable_chart(fig_age_bar, height=450, chart_width=2000)

with col2:
    # Pie chart
    fig_age_pie = px.pie(
        age_data,
        values='suicides_no',
        names='age',
        title="Distribution of Suicides by Age Group",
        color_discrete_sequence=px.colors.sequential.Reds
    )
    fig_age_pie.update_layout(
        height=400,
        width=750, # Wide enough for legend
        font=dict(color='black'),
        legend=dict(font=dict(color='black'))
    )
    render_scrollable_chart(fig_age_pie, height=450, chart_width=1800)

# Insights
st.info(f"💡 **Insight**: The **{age_data.iloc[0]['age']}** age group has the highest average rate at "
        f"**{age_data.iloc[0]['suicide_rate']:.1f} per 100K**")

st.markdown("---")

# =====================================
# GENDER ANALYSIS
# =====================================

st.markdown("## ⚧ Gender Comparison")

gender_data = df_filtered.groupby('sex').agg({
    'suicides_no': 'sum',
    'suicide_rate': 'mean',
    'population': 'sum'
}).reset_index()

col_g1, col_g2, col_g3 = st.columns(3)

with col_g1:
    male_rate = gender_data[gender_data['sex'] == 'male']['suicide_rate'].values[0]
    st.metric("Male Rate", f"{male_rate:.1f} per 100K")

with col_g2:
    female_rate = gender_data[gender_data['sex'] == 'female']['suicide_rate'].values[0]
    st.metric("Female Rate", f"{female_rate:.1f} per 100K")

with col_g3:
    ratio = male_rate / female_rate
    st.metric("Male/Female Ratio", f"{ratio:.1f}x", "Males higher")

# Gender comparison chart
fig_gender = go.Figure()

for gender in ['male', 'female']:
    data = gender_data[gender_data['sex'] == gender]
    fig_gender.add_trace(go.Bar(
        name=gender.title(),
        x=['Suicide Rate'],
        y=[data['suicide_rate'].values[0]],
        marker_color=GENDER_COLORS[gender],
        text=[f"{data['suicide_rate'].values[0]:.1f}"],
        textposition='outside'
    ))

fig_gender.update_layout(
    title="Gender Comparison - Average Suicide Rates",
    yaxis_title="Suicides per 100K Population",
    barmode='group',
    height=400,
    width=800,
    template='plotly_white',
    font=dict(color='black'),
    legend=dict(
        font=dict(color="black", size=14),
        title=dict(font=dict(color="black"))
    ),
    showlegend=True
)

render_scrollable_chart(fig_gender, height=450, chart_width=2000)

st.markdown("---")

# =====================================
# AGE-GENDER INTERACTION
# =====================================

st.markdown("## 🔍 Age-Gender Interaction Analysis")

# Heatmap
age_gender = df_filtered.pivot_table(
    values='suicide_rate',
    index='age',
    columns='sex',
    aggfunc='mean'
)

fig_heatmap = go.Figure(data=go.Heatmap(
    z=age_gender.values,
    x=['Female', 'Male'],
    y=age_gender.index,
    colorscale='YlOrRd',
    text=age_gender.values.round(1),
    texttemplate='%{text}',
    textfont={"size":14},
    colorbar=dict(title="Rate per 100K")
))

fig_heatmap.update_layout(
    title="Suicide Rate Heatmap: Age × Gender",
    xaxis_title="Gender",
    yaxis_title="Age Group",
    height=400,
    template='plotly_white'
)

render_scrollable_chart(fig_heatmap, height=500, chart_width=2000)

# Grouped bar chart
age_gender_long = df_filtered.groupby(['age', 'sex'])['suicide_rate'].mean().reset_index()
age_gender_long['sex'] = age_gender_long['sex'].str.title()  # Capitalize for legend

fig_grouped = px.bar(
    age_gender_long,
    x='age',
    y='suicide_rate',
    color='sex',
    barmode='group',
    title="Suicide Rates by Age and Gender",
    labels={'suicide_rate': 'Rate per 100K', 'sex': 'Gender'},
    color_discrete_map={'Male': GENDER_COLORS['male'], 'Female': GENDER_COLORS['female']}
)

fig_grouped.update_layout(
    height=400, 
    width=900,
    template='plotly_white',
    font=dict(color='black'),
    legend=dict(font=dict(color="black"))
)
render_scrollable_chart(fig_grouped, height=500, chart_width=2200)

st.markdown("---")

# =====================================
# DISTRIBUTION ANALYSIS
# =====================================

st.markdown("## 📦 Distribution Analysis")

# Box plots
fig_box = go.Figure()

for gender in ['male', 'female']:
    data = df_filtered[df_filtered['sex'] == gender]['suicide_rate']
    fig_box.add_trace(go.Box(
        y=data,
        name=gender.title(),
        marker_color=GENDER_COLORS[gender],
        boxmean='sd'
    ))

fig_box.update_layout(
    title="Distribution of Suicide Rates by Gender",
    yaxis_title="Suicide Rate (per 100K)",
    height=500,
    width=800,
    template='plotly_white',
    showlegend=True,
    legend=dict(font=dict(color="black"))
)

render_scrollable_chart(fig_box, height=500, chart_width=2000)

st.info("""
📘 **Box Plot Interpretation**:
- **Box**: Middle 50% of data (IQR)
- **Line in box**: Median
- **Whiskers**: Range of most data
- **Dots**: Outliers
- **X**: Mean
""")

st.markdown("---")

# =====================================
# TEMPORAL DEMOGRAPHICS
# =====================================

st.markdown("## 📈 Demographic Trends Over Time")

# Age trends over time
age_yearly = df_filtered.groupby(['year', 'age'])['suicide_rate'].mean().reset_index()

fig_age_time = px.line(
    age_yearly,
    x='year',
    y='suicide_rate',
    color='age',
    title="Suicide Rates by Age Group Over Time",
    labels={'suicide_rate': 'Rate per 100K'},
    color_discrete_sequence=px.colors.qualitative.Bold
)

fig_age_time.update_layout(
    height=500,
    hovermode='x unified',
    template='plotly_white'
)

render_scrollable_chart(fig_age_time, height=500, chart_width=2400)

# Gender gap over time
gender_yearly = df_filtered.groupby(['year', 'sex'])['suicide_rate'].mean().reset_index()
gender_wide = gender_yearly.pivot(index='year', columns='sex', values='suicide_rate')
gender_wide['gap'] = gender_wide['male'] - gender_wide['female']
gender_wide = gender_wide.reset_index()

fig_gap = go.Figure()

fig_gap.add_trace(go.Scatter(
    x=gender_wide['year'],
    y=gender_wide['gap'],
    mode='lines+markers',
    name='Gender Gap',
    line=dict(color=THEME_COLORS['danger'], width=2),
    fill='tozeroy'
))

fig_gap.update_layout(
    title="Gender Gap in Suicide Rates Over Time",
    xaxis_title="Year",
    yaxis_title="Gap (Male - Female) per 100K",
    height=400,
    template='plotly_white'
)

render_scrollable_chart(fig_gap, height=400, chart_width=2000)

st.markdown("---")

# Summary statistics
st.markdown("## 📊 Statistical Summary")

summary_stats = df_filtered.groupby('sex')['suicide_rate'].describe().round(2).reset_index()

# Style the table
st.markdown("""
<style>
.demo-stats-table {
    width: 100% !important;
    border-collapse: collapse !important;
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.12) !important;
    margin: 20px 0;
}

.demo-stats-table thead {
    background: linear-gradient(135deg, #6366f1 0%, #818cf8 100%) !important;
}

.demo-stats-table thead th {
    background: linear-gradient(135deg, #6366f1 0%, #818cf8 100%) !important;
    color: white !important;
    padding: 14px 16px !important;
    height: 52px !important;
    text-align: center !important;
    font-weight: 700 !important;
    font-size: 13px !important;
    text-transform: uppercase !important;
    letter-spacing: 0.5px !important;
    border: none !important;
    vertical-align: middle !important;
}

.demo-stats-table tbody td {
    padding: 14px 16px !important;
    height: 52px !important;
    border-bottom: 1px solid #e2e8f0 !important;
    font-size: 14px !important;
    color: #334155 !important;
    vertical-align: middle !important;
    text-align: center !important;
}

.demo-stats-table tbody tr:nth-child(even) {
    background-color: #f8fafc !important;
}

.demo-stats-table tbody tr:hover {
    background-color: #e0e7ff !important;
    transition: background-color 0.2s ease;
}

.demo-stats-table tbody td:first-child {
    font-weight: 700 !important;
    color: #0f172a !important;
    text-align: left !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown(summary_stats.to_html(classes='demo-stats-table', index=False), unsafe_allow_html=True)

# Footer
create_footer()

"""
🇵🇰 Pakistan Focus Page
Dedicated analysis of Pakistan suicide trends with regional comparisons
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sys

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
    get_plotly_theme,
    render_scrollable_chart
)


from utils.theme import THEME_COLORS, get_theme_css, create_metric_card, initialize_session_state
from utils.kpis import calculate_country_kpis, format_number, format_rate

st.set_page_config(
    page_title="Pakistan Focus",
    page_icon="📍",
    layout="wide"
)
# Apply custom CSS first
apply_custom_css()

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
    title="Pakistan - Suicide Analysis",
    subtitle="Comprehensive Analysis & Regional Comparison"
)

# Check if Pakistan data exists
pakistan_data = df[df['country'] == 'Pakistan']

if len(pakistan_data) == 0:
    st.warning("⚠️ Pakistan data not found in dataset. Showing comparison with South Asian neighbors only.")
    show_pakistan = False
else:
    show_pakistan = True
    st.success(f"✅ Found {len(pakistan_data)} records for Pakistan ({pakistan_data['year'].min()}-{pakistan_data['year'].max()})")

st.markdown("---")

# Pakistan KPIs
if show_pakistan:
    st.markdown("## 📊 Pakistan Key Metrics")
    
    pak_kpis = calculate_country_kpis(df, 'Pakistan')
    
    if pak_kpis:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(create_metric_card(
                "Total Suicides",
                format_number(pak_kpis['total_suicides']),
                "All years combined"
            ), unsafe_allow_html=True)
        
        with col2:
            st.markdown(create_metric_card(
                "Average Rate",
                format_rate(pak_kpis['avg_rate']),
                f"Peak: {pak_kpis['peak_year']}"
            ), unsafe_allow_html=True)
        
        with col3:
            st.markdown(create_metric_card(
                "Gender Gap",
                f"{pak_kpis['male_female_ratio']:.1f}x",
                "Male/Female ratio"
            ), unsafe_allow_html=True)
        
        with col4:
            st.markdown(create_metric_card(
                "Highest Risk Age",
                pak_kpis['highest_risk_age'],
                "Most vulnerable group"
            ), unsafe_allow_html=True)
    
    st.markdown("---")

# Regional Comparison
st.markdown("## 🌏 South Asian Regional Comparison")

south_asian_countries = ['Pakistan', 'India', 'Bangladesh', 'Sri Lanka', 'Nepal', 'Afghanistan', 'Iran']
regional_data = df[df['country'].isin(south_asian_countries)]

available_countries = regional_data['country'].unique().tolist()
st.info(f"📍 Analyzing {len(available_countries)} South Asian countries: {', '.join(available_countries)}")

# Regional trends over time
regional_yearly = regional_data.groupby(['year', 'country']).agg({
    'suicides_no': 'sum',
    'population': 'sum'
}).reset_index()
regional_yearly['suicide_rate'] = (regional_yearly['suicides_no'] / regional_yearly['population']) * 100000

fig_regional = px.line(
    regional_yearly,
    x='year',
    y='suicide_rate',
    color='country',
    title="Suicide Rate Trends - South Asian Countries",
    labels={'suicide_rate': 'Rate per 100K', 'year': 'Year'},
    color_discrete_sequence=px.colors.qualitative.Bold
)

fig_regional.update_traces(mode='lines+markers', marker=dict(size=5))
fig_regional.update_layout(
    height=500,
    hovermode='x unified',
    template='plotly_white',
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
)

render_scrollable_chart(fig_regional, height=500, chart_width=2400)

st.markdown("---")

# Average rates comparison
st.markdown("### 📊 Average Suicide Rates (Overall)")

regional_avg = regional_data.groupby('country').agg({
    'suicides_no': 'sum',
    'population': 'sum'
}).reset_index()
regional_avg['avg_rate'] = (regional_avg['suicides_no'] / regional_avg['population']) * 100000
regional_avg = regional_avg.sort_values('avg_rate', ascending=True)

fig_avg = go.Figure(go.Bar(
    x=regional_avg['avg_rate'],
    y=regional_avg['country'],
    orientation='h',
    marker=dict(
        color=regional_avg['avg_rate'],
        colorscale='Viridis',
        showscale=True
    ),
    text=regional_avg['avg_rate'].apply(lambda x: f'{x:.1f}'),
    textposition='outside'
))

fig_avg.update_layout(
    title="Average Suicide Rates - Regional Comparison",
    xaxis_title="Suicides per 100K Population",
    yaxis_title="Country",
    height=400,
    template='plotly_white'
)

render_scrollable_chart(fig_avg, height=400, chart_width=2000)

# Pakistan-specific analysis
if show_pakistan:
    st.markdown("---")
    st.markdown("## 🔍 Pakistan Detailed Analysis")
    
    tab1, tab2, tab3 = st.tabs(["📈 Trends", "👥 Demographics", "🎯 Insights"])
    
    with tab1:
        st.markdown("### Pakistan Suicide Rate Over Time")
        
        # Overall trend
        pak_yearly = pakistan_data.groupby('year').agg({
            'suicides_no': 'sum',
            'population': 'sum'
        }).reset_index()
        pak_yearly['suicide_rate'] = (pak_yearly['suicides_no'] / pak_yearly['population']) * 100000
        
        fig_pak_trend = go.Figure()
        
        fig_pak_trend.add_trace(go.Scatter(
            x=pak_yearly['year'],
            y=pak_yearly['suicide_rate'],
            mode='lines+markers',
            name='Pakistan',
            line=dict(color='green', width=3),
            marker=dict(size=8),
            fill='tozeroy',
            fillcolor='rgba(0, 128, 0, 0.1)'
        ))
        
        fig_pak_trend.update_layout(
            title="Pakistan - Suicide Rate Trend",
            xaxis_title="Year",
            yaxis_title="Suicides per 100K Population",
            height=400,
            template='plotly_white',
            hovermode='x'
        )
        
        render_scrollable_chart(fig_pak_trend, height=400, chart_width=2000)
        
        # Gender breakdown
        st.markdown("### Gender Breakdown")
        
        pak_gender = pakistan_data.groupby(['year', 'sex']).agg({
            'suicides_no': 'sum',
            'population': 'sum'
        }).reset_index()
        pak_gender['suicide_rate'] = (pak_gender['suicides_no'] / pak_gender['population']) * 100000
        
        fig_pak_gender = px.line(
            pak_gender,
            x='year',
            y='suicide_rate',
            color='sex',
            title="Pakistan - Gender Comparison",
            labels={'suicide_rate': 'Rate per 100K'},
            color_discrete_map={'male': '#0173B2', 'female': '#DE8F05'}
        )
        
        fig_pak_gender.update_layout(height=400, template='plotly_white')
        render_scrollable_chart(fig_pak_gender, height=400, chart_width=2000)
    
    with tab2:
        st.markdown("### Age Group Distribution")
        
        pak_age = pakistan_data.groupby('age')['suicide_rate'].mean().sort_values(ascending=False).reset_index()
        
        fig_pak_age = px.bar(
            pak_age,
            x='age',
            y='suicide_rate',
            title="Pakistan - Suicide Rates by Age Group",
            labels={'suicide_rate': 'Rate per 100K', 'age': 'Age Group'},
            color='suicide_rate',
            color_continuous_scale='Reds'
        )
        
        fig_pak_age.update_layout(height=400, template='plotly_white')
        render_scrollable_chart(fig_pak_age, height=400, chart_width=2000)
        
        st.markdown("### Gender-Age Matrix")
        
        pak_heatmap = pakistan_data.pivot_table(
            values='suicide_rate',
            index='age',
            columns='sex',
            aggfunc='mean'
        )
        
        fig_pak_heatmap = go.Figure(data=go.Heatmap(
            z=pak_heatmap.values,
            x=['Female', 'Male'],
            y=pak_heatmap.index,
            colorscale='YlOrRd',
            text=pak_heatmap.values.round(1),
            texttemplate='%{text}',
            colorbar=dict(title="Rate")
        ))
        
        fig_pak_heatmap.update_layout(
            title="Pakistan - Rate by Age & Gender",
            height=400,
            template='plotly_white'
        )
        
        render_scrollable_chart(fig_pak_heatmap, height=400, chart_width=2000)
    
    with tab3:
        st.markdown("### 💡 Key Insights for Pakistan")
        
        # Calculate insights
        male_rate = pakistan_data[pakistan_data['sex'] == 'male']['suicide_rate'].mean()
        female_rate = pakistan_data[pakistan_data['sex'] == 'female']['suicide_rate'].mean()
        
        # Global comparison
        global_avg = df['suicide_rate'].mean()
        pak_avg = pakistan_data['suicide_rate'].mean()
        
        insights = f"""
        **🔍 Pakistan Analysis Summary:**
        
        1. **Overall Rate**: Pakistan's average suicide rate is **{pak_avg:.1f} per 100K**, which is 
           {'**higher**' if pak_avg > global_avg else '**lower**'} than the global average of {global_avg:.1f} per 100K.
        
        2. **Gender Disparity**: Males have **{male_rate/female_rate:.1f}x** higher rates than females 
           ({male_rate:.1f} vs {female_rate:.1f} per 100K).
        
        3. **Most Vulnerable**: The **{pak_kpis['highest_risk_age']}** age group shows the highest risk.
        
        4. **Peak Year**: Highest rate occurred in **{pak_kpis['peak_year']}** with {pak_kpis['peak_rate']:.1f} per 100K.
        
        5. **Trend**: Pakistan shows a **{pak_kpis.get('trend_direction', 'stable')}** trend 
           ({'increase' if pak_kpis.get('trend_change_pct', 0) > 0 else 'decrease'} of 
           {abs(pak_kpis.get('trend_change_pct', 0)):.1f}%).
        """
        
        st.markdown(insights)
        
        st.markdown("---")
        st.markdown("### 📌 Recommendations")
        
        st.info("""
        **Based on the data analysis:**
        
        - 🎯 Focus prevention efforts on the **{0}** age group
        - 👨 Address male-specific risk factors (significantly higher rates)
        - 📊 Monitor trends carefully, especially in recent years
        - 🤝 Learn from regional neighbors with lower rates
        - 💚 Strengthen mental health infrastructure and awareness
        """.format(pak_kpis['highest_risk_age']))

else:
    st.warning("""
    ### ℹ️ Pakistan Data Not Available
    
    Pakistan data was not included in the original dataset. To add Pakistan data:
    
    1. Obtain Pakistan suicide statistics from WHO or national sources
    2. Add rows to the dataset with Pakistan's data
    3. Re-run the cleaning pipeline
    4. This page will automatically update
    
    **Alternative**: View the regional comparison above to see how South Asian countries compare.
    """)

st.markdown("---")
st.markdown("""
<div style='background-color: #FFF3CD; padding: 15px; border-radius: 5px;'>
    <p style='margin: 0;'><b>🆘 Pakistan Crisis Resources:</b><br>
    Mental Health Helpline: 0800-00786 (Umang)<br>
    <a href='https://findahelpline.com/countries/pk' target='_blank'>Additional Pakistan Resources</a></p>
</div>
""", unsafe_allow_html=True)

# Footer
create_footer()

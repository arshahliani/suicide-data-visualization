"""
📊 Key Findings & Recommendations
Storytelling, insights, and recommendations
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


from utils.theme import get_theme_css, THEME_COLORS
from utils.kpis import calculate_global_kpis, format_number

st.set_page_config(
    page_title="Key Findings",
    page_icon="📊",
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

# Calculate global KPIs
kpis = calculate_global_kpis(df)

# Header
st.title("📊 Key Findings & Recommendations")
st.markdown("### What did we discover? What does it mean? What should we do?")

st.markdown("---")

# =====================================
# EXECUTIVE SUMMARY
#=====================================

# =====================================
# EXECUTIVE SUMMARY
#=====================================

st.markdown("## 📋 Executive Summary")

col_sum1, col_sum2, col_sum3, col_sum4 = st.columns(4)

with col_sum1:
    create_kpi_card("Global Trend", f"{kpis['trend_direction'].title()}", f"{abs(kpis['trend_change_pct']):.1f}%", icon="📈")

with col_sum2:
    create_kpi_card("Gender Gap", f"{kpis['male_female_ratio']:.1f}x", "Male Risk", icon="⚧")

with col_sum3:
    create_kpi_card("High Risk Age", f"{kpis['highest_risk_age']}", "Years", icon="👴")

with col_sum4:
    create_kpi_card("Scope", f"{format_number(kpis['total_suicides'])}", "Lives Lost", icon="🕊️")

st.markdown("---")

# =====================================
# TOP INSIGHTS
# =====================================

st.markdown("## 💡 Key Insights")

col_ins1, col_ins2 = st.columns(2)

with col_ins1:
    st.info("""
    ### 🌍 Global Patterns
    - **Male Vulnerability**: Males consistently 2-4x higher rates everywhere.
    - **Age Correlation**: Risk increases with age; elderly are most vulnerable.
    - **Economic Paradox**: High rates found in both wealthy and poor nations.
    - **Regional Clusters**: Eastern Europe/Asia show distinct high-rate clusters.
    """)

with col_ins2:
    st.success("""
    ### 🎯 Critical Findings
    - **Young Males**: Rising trends in 15-24 male demographic.
    - **Stability**: Global rates relatively stable despite regional shifts.
    - **Data Gap**: Likely underreporting due to stigma/criminalization.
    - **Hope**: Countries with mental health investment show lower rates.
    """)

st.markdown("---")

# =====================================
# CORRELATIONS
# =====================================

st.markdown("## 🔗 Correlation Analysis")

# Prepare data for correlation
if all(col in df.columns for col in ['suicide_rate', 'year', 'population']):
    
    # Create correlation DataFrame
    numeric_cols = []
    
    if 'suicide_rate' in df.columns:
        numeric_cols.append('suicide_rate')
    if 'year' in df.columns:
        numeric_cols.append('year')
    
    # Add GDP if exists
    gdp_col = next((col for col in df.columns if 'gdp' in col.lower()), None)
    if gdp_col:
        numeric_cols.append(gdp_col)
    
    # Add HDI if exists
    hdi_col = next((col for col in df.columns if 'hdi' in col.lower()), None)
    if hdi_col:
        numeric_cols.append(hdi_col)
    
    if len(numeric_cols) >= 2:
        corr_matrix = df[numeric_cols].corr()
        
        fig_corr = go.Figure(data=go.Heatmap(
            z=corr_matrix.values,
            x=corr_matrix.columns,
            y=corr_matrix.columns,
            colorscale='RdBu_r',
            zmid=0,
            text=corr_matrix.values.round(3),
            texttemplate='%{text}',
            textfont={"size":12},
            colorbar=dict(title="Correlation")
        ))
        
        fig_corr.update_layout(
            title="Correlation Matrix of Key Variables",
            height=500,
            template='plotly_white'
        )
        
        render_scrollable_chart(fig_corr, height=600, chart_width=2000)
        
        st.warning("""
        ⚠️ **Important**: Correlation does NOT imply causation! These relationships may be driven by 
        confounding variables not captured in this dataset.
        """)

st.markdown("---")

# =====================================
# RECOMMENDATIONS
# =====================================

st.markdown("## 🎯 Recommendations")

# Policy Recommendations
st.markdown("### 🏛️ Policy Recommendations")

col_p1, col_p2, col_p3 = st.columns(3)

with col_p1:
    st.markdown("""
    <div style='background: linear-gradient(135deg, #3b82f6 0%, #60a5fa 100%); padding: 20px; border-radius: 12px; box-shadow: 0 4px 12px rgba(59, 130, 246, 0.2); margin-bottom: 20px;'>
        <h4 style='color: white; margin: 0 0 12px 0; font-size: 16px;'>⚡ Immediate (0-1 year)</h4>
        <ul style='color: white; margin: 0; padding-left: 20px; font-size: 14px; line-height: 1.8;'>
            <li><strong>24/7 Crisis Hotlines</strong> with multi-lingual support</li>
            <li><strong>Data Systems</strong> for better surveillance</li>
            <li><strong>Training</strong> for healthcare workers & teachers</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col_p2:
    st.markdown("""
    <div style='background: linear-gradient(135deg, #8b5cf6 0%, #a78bfa 100%); padding: 20px; border-radius: 12px; box-shadow: 0 4px 12px rgba(139, 92, 246, 0.2); margin-bottom: 20px;'>
        <h4 style='color: white; margin: 0 0 12px 0; font-size: 16px;'>⏳ Medium-term (1-3 years)</h4>
        <ul style='color: white; margin: 0; padding-left: 20px; font-size: 14px; line-height: 1.8;'>
            <li><strong>5% Health Budget</strong> to mental health</li>
            <li><strong>Mental Health Clinics</strong> in underserved areas</li>
            <li><strong>Crisis Apps</strong> & online counseling platforms</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col_p3:
    st.markdown("""
    <div style='background: linear-gradient(135deg, #10b981 0%, #34d399 100%); padding: 20px; border-radius: 12px; box-shadow: 0 4px 12px rgba(16, 185, 129, 0.2); margin-bottom: 20px;'>
        <h4 style='color: white; margin: 0 0 12px 0; font-size: 16px;'>🎯 Long-term (3+ years)</h4>
        <ul style='color: white; margin: 0; padding-left: 20px; font-size: 14px; line-height: 1.8;'>
            <li><strong>Target High-Risk</strong> groups (elderly, males)</li>
            <li><strong>De-stigmatize</strong> mental health issues</li>
            <li><strong>Global Collaboration</strong> on best practices</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Research Priorities
st.markdown("### 🔬 Research Priorities")

col_r1, col_r2 = st.columns(2)

with col_r1:
    st.markdown("""
    <div style='background: #fff7ed; padding: 20px; border-radius: 12px; border-left: 4px solid #ea580c; box-shadow: 0 2px 8px rgba(234, 88, 12, 0.1); margin-bottom: 20px;'>
        <h4 style='color: #9a3412; margin: 0 0 12px 0; font-size: 16px;'>🔍 Critical Questions</h4>
        <ul style='color: #7c2d12; margin: 0; padding-left: 20px; font-size: 14px; line-height: 1.8;'>
            <li><strong>Why do males have 3-4x higher rates?</strong> Gender norms, help-seeking behavior</li>
            <li><strong>What interventions work best?</strong> Cost-effectiveness & cultural adaptation</li>
            <li><strong>How to predict risk?</strong> ML models, biomarkers, social patterns</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col_r2:
    st.markdown("""
    <div style='background: #fef3c7; padding: 20px; border-radius: 12px; border-left: 4px solid #f59e0b; box-shadow: 0 2px 8px rgba(245, 158, 11, 0.1); margin-bottom: 20px;'>
        <h4 style='color: #92400e; margin: 0 0 12px 0; font-size: 16px;'>📊 Recommended Studies</h4>
        <ul style='color: #78350f; margin: 0; padding-left: 20px; font-size: 14px; line-height: 1.8;'>
            <li><strong>Longitudinal:</strong> Track cohorts across decades</li>
            <li><strong>Intervention:</strong> Randomized controlled trials</li>
            <li><strong>Cross-cultural:</strong> Learn from low-rate countries</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Individual Actions
st.markdown("### 👤 Individual Actions")

col_i1, col_i2 = st.columns(2)

with col_i1:
    st.markdown("""
    <div style='background: #fef2f2; padding: 20px; border-radius: 12px; border-left: 4px solid #dc2626; box-shadow: 0 2px 8px rgba(220, 38, 38, 0.1); margin-bottom: 20px; min-height: 180px;'>
        <h4 style='color: #991b1b; margin: 0 0 12px 0; font-size: 16px;'>🆘 If You're Struggling</h4>
        <p style='color: #7f1d1d; margin: 0 0 8px 0; font-size: 14px; line-height: 1.6;'>
            <strong>Immediate:</strong> Call <strong style='font-size: 16px;'>988</strong> (US) or go to ER<br>
            <strong>Ongoing:</strong> See mental health professional, join support groups<br>
            <strong>Remember:</strong> You're not alone. Recovery is possible.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col_i2:
    st.markdown("""
    <div style='background: #dbeafe; padding: 20px; border-radius: 12px; border-left: 4px solid #2563eb; box-shadow: 0 2px 8px rgba(37, 99, 235, 0.1); margin-bottom: 20px; min-height: 180px;'>
        <h4 style='color: #1e40af; margin: 0 0 12px 0; font-size: 16px;'>🤝 Helping Someone</h4>
        <p style='color: #1e3a8a; margin: 0 0 8px 0; font-size: 14px; line-height: 1.6;'>
            <strong>Ask</strong> directly • <strong>Listen</strong> without judgment<br>
            <strong>Stay</strong> with them • <strong>Help</strong> connect to resources<br>
            <strong>Follow up</strong> regularly to show you care
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# =====================================
st.markdown("---")

# Final Thoughts & Resources
st.markdown("""
<div style='background-color: #f8fafc; padding: 24px; border-radius: 12px; border: 1px solid #e2e8f0;'>
    <h3 style='margin-top: 0; color: #0f172a;'>🎓 Final Thoughts & Limitations</h3>
    <p style='color: #475569; margin-bottom: 24px;'>
        This analysis reveals critical global patterns but is limited by data quality variations, potential underreporting due to stigma, 
        and the lack of recent post-2016 data. However, the findings consistently point to the urgent need for targeted mental health 
        investments and de-stigmatization efforts.
    </p>
    
    <div style='background-color: #f0f9ff; padding: 16px; border-radius: 8px; border-left: 4px solid #0284c7;'>
        <strong style='color: #0369a1; display: block; margin-bottom: 8px;'>🆘 Help & Crisis Resources</strong>
        <span style='color: #075985;'>
            If you or someone you know is struggling, help is available. 
            International: <a href='https://findahelpline.com' target='_blank' style='color: #0284c7; font-weight: 700;'>findahelpline.com</a> | 
            US: <strong>988</strong> | 
            Crisis Text Line: Text HOME to <strong>741741</strong>
        </span>
    </div>
</div>
""", unsafe_allow_html=True)

# Footer
create_footer()

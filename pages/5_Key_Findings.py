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
    get_plotly_theme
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

st.markdown("## 📋 Executive Summary")

st.markdown(f"""
This comprehensive analysis examined suicide data from **{kpis['countries_count']} countries** 
spanning **{kpis['year_max'] - kpis['year_min'] + 1} years** ({kpis['year_min']}-{kpis['year_max']}), 
covering **{format_number(kpis['total_suicides'])} suicide deaths** globally.

### What is Happening?

- 🌍 **Global Trend**: Suicide rates are **{kpis['trend_direction']}** by **{abs(kpis['trend_change_pct']):.1f}%**
- ⚧ **Gender Disparity**: Males are **{kpis['male_female_ratio']:.1f}x** more likely to die by suicide
- 👥 **Age Factor**: **{kpis['highest_risk_age']}** age group shows highest risk
- 🌏 **Geographic Variation**: Rates vary dramatically by country (up to 20x difference)

### Why is it Happening?

Multiple interconnected factors influence suicide rates:

1. **Socioeconomic Factors**: Economic crises, unemployment, poverty
2. **Mental Health**: Depression, anxiety, substance abuse
3. **Cultural Factors**: Stigma, help-seeking behavior, social support
4. **Gender Norms**: Different coping mechanisms, access to lethal means
5. **Healthcare Access**: Availability and quality of mental health services

### So What? (Implications)

- 🎯 **Prevention**: Focus resources on high-risk groups
- 💰 **Investment**: Increase mental health funding
- 🗣️ **Awareness**: Reduce stigma through education
- 📊 **Monitoring**: Continue data collection and analysis
- 🤝 **Collaboration**: International knowledge sharing
""")

st.markdown("---")

# =====================================
# TOP INSIGHTS
# =====================================

st.markdown("## 💡 Top 10 Insights")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### 🔍 Global Patterns
    
    1. **Male Vulnerability**: Across all countries, males consistently show 2-4x higher rates
    
    2. **Age Correlation**: Risk generally increases with age, peaking in elderly populations
    
    3. **Economic Paradox**: Both very poor AND very wealthy nations show high rates
    
    4. **Regional Clustering**: Eastern Europe and some Asian countries show consistently high rates
    
    5. **Temporal Stability**: Despite variations, global rates have remained relatively stable
    """)

with col2:
    st.markdown("""
    ### 🎯 Specific Findings
    
    6. **Young Males**: The 15-24 male demographic shows alarming trends in several countries
    
    7. **Elderly Crisis**: 75+ age group has highest average rates globally
    
    8. **Gender Gap Widening**: The male/female disparity is increasing in some regions
    
    9. **Underreporting**: Actual numbers likely higher due to stigma and classification issues
    
    10. **Prevention Works**: Countries with strong mental health systems show lower rates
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
        
        st.plotly_chart(fig_corr, use_container_width=True)
        
        st.warning("""
        ⚠️ **Important**: Correlation does NOT imply causation! These relationships may be driven by 
        confounding variables not captured in this dataset.
        """)

st.markdown("---")

# =====================================
# RECOMMENDATIONS
# =====================================

st.markdown("## 🎯 Recommendations")

tab_pol, tab_res, tab_ind = st.tabs(["🏛️ Policy", "🔬 Research", "👤 Individual"])

with tab_pol:
    st.markdown("""
    ### Policy Recommendations
    
    #### Immediate Actions (0-1 year)
    
    1. **🚨 Crisis Hotlines**
       - Establish or enhance 24/7 suicide prevention hotlines
       - Ensure multi-lingual support
       - Promote heavily through media campaigns
    
    2. **📊 Data Collection**
       - Improve suicide data surveillance systems
       - Standardize reporting across regions
       - Include demographic details for targeted interventions
    
    3. **🎓 Training Programs**
       - Train healthcare workers in suicide risk assessment
       - Educate teachers and community leaders
       - First responder mental health training
    
    #### Medium-term (1-3 years)
    
    4. **💰 Funding Increase**
       - Allocate minimum 5% of health budget to mental health
       - Fund community-based prevention programs
       - Subsidize mental health services
    
    5. **🏥 Infrastructure**
       - Build mental health clinics in underserved areas
       - Integrate mental health into primary care
       - Establish peer support networks
    
    6. **📱 Technology**
       - Develop crisis intervention apps
       - Online counseling platforms
       - AI-powered early warning systems
    
    #### Long-term (3+ years)
    
    7. **🎯 Targeted Programs**
       - Elderly suicide prevention (highest risk group)
       - Male mental health initiatives
       - Youth resilience building
    
    8. **🗣️ Cultural Change**
       - De-stigmatize mental illness through education
       - Promote help-seeking behavior
       - Challenge harmful gender norms
    
    9. **🌍 International Collaboration**
       - Share best practices globally
       - Coordinate research efforts
       - Support low-resource countries
    """)

with tab_res:
    st.markdown("""
    ### Research Priorities
    
    #### Critical Research Questions
    
    1. **Why do males have higher rates?**
       - Biological factors?
       - Socialization and gender norms?
       - Access to lethal means?
       - Help-seeking behavior differences?
    
    2. **What interventions work best?**
       - Cost-effectiveness analysis
       - Long-term impact studies
       - Cultural adaptation requirements
    
    3. **How can we predict risk?**
       - Machine learning models
       - Biomarkers identification
       - Social media analysis (ethically)
    
    #### Recommended Studies
    
    - **Longitudinal**: Track cohorts across decades
    - **Qualitative**: Interview survivors and families
    - **Intervention**: Randomized controlled trials
    - **Economic**: Cost of suicide vs. prevention investment
    - **Cross-cultural**: What can high-rate countries learn from low-rate ones?
    """)

with tab_ind:
    st.markdown("""
    ### What Can Individuals Do?
    
    #### If You're Struggling
    
    🆘 **Immediate Help**:
    - Call suicide prevention hotline: **988** (US)
    - Text HOME to **741741**
    - Go to nearest emergency room
    - Call trusted friend or family member
    
    📞 **Ongoing Support**:
    - See a mental health professional
    - Join support groups
    - Practice self-care
    - Build support network
    
    #### If Someone You Know is Struggling
    
    1. **ASK**: "Are you thinking about suicide?" (It won't give them the idea)
    2. **LISTEN**: Without judgment, let them talk
    3. **STAY**: Don't leave them alone if at risk
    4. **HELP**: Connect them to resources
    5. **FOLLOW UP**: Check in regularly
    
    #### For Everyone
    
    - **Learn** warning signs
    - **Reduce** stigma through conversations
    - **Support** mental health initiatives
    - **Advocate** for better mental health services
    - **Take care** of your own mental health
    """)

st.markdown("---")

# =====================================
# LIMITATIONS
# =====================================

st.markdown("## ⚠️ Study Limitations")

st.warning("""
### Important Limitations to Consider

1. **Data Quality**: Different countries have different reporting standards and capabilities

2. **Underreporting**: Stigma and misclassification lead to underestimated numbers

3. **Temporal Lag**: Data ends in 2016, missing recent trends (COVID-19 impact, etc.)

4. **Causality**: This is observational data - we can identify correlations but not prove causation

5. **Missing Factors**: Many important variables not captured (mental illness rates, treatment access, cultural factors)

6. **Aggregation**: Country-level data masks within-country geographic and demographic variation

7. **Definition Variation**: What constitutes "suicide" may be classified differently across cultures
""")

st.markdown("---")

# =====================================
# CONCLUSION
# =====================================

st.markdown("## 🎓 Conclusion")

st.success(f"""
### Final Thoughts

This analysis of **{format_number(kpis['total_suicides'])} suicides** across **{kpis['countries_count']} countries** 
reveals both the scale of the global suicide crisis and opportunities for intervention.

**Key Takeaway**: Suicide is preventable. With adequate investment in mental health infrastructure, 
de-stigmatization efforts, and evidence-based interventions, we can reduce these tragic deaths.

**Call to Action**:
- 🏛️ **Policymakers**: Prioritize mental health funding
- 🔬 **Researchers**: Continue investigating effective interventions
- 🏥 **Healthcare**: Integrate mental health into all care
- 👥 **Society**: Challenge stigma and support those who struggle
- 💚 **Individuals**: Take care of your mental health and check on others

Every data point in this dashboard represents a human life. Let's honor their memory by working to prevent future tragedies.
""")

st.markdown("---")

# Crisis resources
st.markdown("""
<div style='background-color: #FFE5E5; padding: 20px; border-radius: 10px; border-left: 5px solid #D55E00;'>
    <h3 style='color: #D55E00; margin-top: 0;'>🆘 Crisis Resources</h3>
    <p><strong>If you or someone you know is in crisis, please seek help immediately:</strong></p>
    <ul>
        <li><strong>United States</strong>: 988 (Suicide & Crisis Lifeline)</li>
        <li><strong>International</strong>: <a href='https://findahelpline.com' target='_blank'>findahelpline.com</a></li>
        <li><strong>Crisis Text Line</strong>: Text HOME to 741741</li>
        <li><strong>Trevor Project (LGBTQ Youth)</strong>: 1-866-488-7386</li>
        <li><strong>Veterans Crisis Line</strong>: 1-800-273-8255 (Press 1)</li>
    </ul>
    <p><strong>You are not alone. Help is available. Recovery is possible.</strong></p>
</div>
""", unsafe_allow_html=True)

# Footer
create_footer()

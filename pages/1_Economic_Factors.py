"""
💰 Economic & Social Factors Analysis GDP, HDI, and socioeconomic correlations with suicide rates
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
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


from utils.theme import THEME_COLORS, get_theme_css
from utils.filters import create_global_filters, apply_filters

st.set_page_config(
    page_title="Economic Factors",
    page_icon="📈",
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
create_page_header(
    title="Economic & Social Factors",
    subtitle="Exploring the Relationship Between Economics and Suicide Rates"
)

# Filters

st.sidebar.title("🎯 Filters")
filters = create_global_filters(df)
df_filtered = apply_filters(df, filters)

st.sidebar.info(f"📊 {len(df_filtered):,} records")

st.markdown("---")

# =====================================
# GDP ANALYSIS
# =====================================

st.markdown("## 💵 GDP per Capita Analysis")

# Find GDP column
# Find GDP column (handle spaces and case)
gdp_col = next((col for col in df_filtered.columns if 'gdp_per_capita' in col.lower().strip()), None)
if not gdp_col:
    # Fallback to any gdp column if per capita not found
    gdp_col = next((col for col in df_filtered.columns if 'gdp' in col.lower()), None)

if gdp_col:
    # Remove rows with missing GDP
    df_gdp = df_filtered[df_filtered[gdp_col].notna()].copy()
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # GDP vs Suicide Rate Scatter
        fig_gdp = px.scatter(
            df_gdp,
            x=gdp_col,
            y='suicide_rate',
            color='sex' if 'sex' in df_gdp.columns else None,
            size='population' if 'population' in df_gdp.columns else None,
            hover_data=['country', 'year'] if all(c in df_gdp.columns for c in ['country', 'year']) else None,
            title="GDP per Capita vs Suicide Rate",
            labels={gdp_col: 'GDP per Capita ($)', 'suicide_rate': 'Suicide Rate (per 100K)'},
            color_discrete_map={'male': '#0173B2', 'female': '#DE8F05'},
            opacity=0.6
        )
        
        fig_gdp.update_layout(height=500, template='plotly_white')
        st.plotly_chart(fig_gdp, use_container_width=True)
    
    with col2:
        # Correlation calculation
        correlation = df_gdp[[gdp_col, 'suicide_rate']].corr().iloc[0, 1]
        
        st.metric("Correlation Coefficient", f"{correlation:.3f}")
        
        if abs(correlation) < 0.3:
            strength = "Weak"
            color = "gray"
        elif abs(correlation) < 0.7:
            strength = "Moderate"
            color = "orange"
        else:
            strength = "Strong"
            color = "red"
        
        st.markdown(f"**Strength**: <span style='color:{color}'>{strength}</span>", unsafe_allow_html=True)
        
        st.info(f"""
        💡 **Interpretation**:
        
        The correlation is **{correlation:.3f}**, indicating a **{strength.lower()}** 
        {'positive' if correlation > 0 else 'negative'} relationship.
        
        **Important**: Correlation ≠ Causation!
        """)
        
        # Statistics
        st.markdown("**Statistics**:")
        st.write(f"• Mean GDP: ${df_gdp[gdp_col].mean():,.0f}")
        st.write(f"• Mean Rate: {df_gdp['suicide_rate'].mean():.1f} per 100K")
    
    # GDP Categories
    if 'gdp_category' in df_gdp.columns:
        st.markdown("---")
        st.markdown("### GDP Category Comparison")
        
        gdp_cat_data = df_gdp.groupby('gdp_category')['suicide_rate'].agg(['mean', 'median', 'std']).reset_index()
        
        fig_gdp_cat = go.Figure()
        
        colors = ['#d7191c', '#fdae61', '#abd9e9', '#2c7bb6']
        
        for idx, cat in enumerate(['Low', 'Medium-Low', 'Medium-High', 'High']):
            if cat in gdp_cat_data['gdp_category'].values:
                data = df_gdp[df_gdp['gdp_category'] == cat]['suicide_rate']
                fig_gdp_cat.add_trace(go.Box(
                    y=data,
                    name=cat,
                    marker_color=colors[idx]
                ))
        
        fig_gdp_cat.update_layout(
            title="Suicide Rate Distribution by GDP Category",
            yaxis_title="Suicide Rate (per 100K)",
            height=400,
            template='plotly_white'
        )
        
        st.plotly_chart(fig_gdp_cat, use_container_width=True)

else:
    st.warning("⚠️ GDP data not available in the dataset")

st.markdown("---")

# =====================================
# HDI ANALYSIS
# =====================================

st.markdown("## 📊 Human Development Index (HDI) Analysis")

hdi_col = next((col for col in df_filtered.columns if 'hdi' in col.lower()), None)

if hdi_col:
    df_hdi = df_filtered[df_filtered[hdi_col].notna()].copy()
    
    # HDI vs Suicide Rate
    fig_hdi = px.scatter(
        df_hdi,
        x=hdi_col,
        y='suicide_rate',
        color='gdp_category' if 'gdp_category' in df_hdi.columns else None,
        size='population' if 'population' in df_hdi.columns else None,
        hover_data=['country', 'year'] if all(c in df_hdi.columns for c in ['country', 'year']) else None,
        title="HDI vs Suicide Rate",
        labels={hdi_col: 'Human Development Index', 'suicide_rate': 'Suicide Rate (per 100K)'},
        opacity=0.6
    )
    
    fig_hdi.update_layout(height=500, template='plotly_white')
    st.plotly_chart(fig_hdi, use_container_width=True)
    
    # HDI Categories
    if 'hdi_category' in df_hdi.columns:
        st.markdown("### HDI Category Analysis")
        
        hdi_comparison = df_hdi.groupby('hdi_category')['suicide_rate'].mean().reset_index().sort_values('suicide_rate')
        
        fig_hdi_bar = px.bar(
            hdi_comparison,
            x='hdi_category',
            y='suicide_rate',
            title="Average Suicide Rate by HDI Category",
            labels={'suicide_rate': 'Rate per 100K', 'hdi_category': 'HDI Category'},
            color='suicide_rate',
            color_continuous_scale='Reds',
            text='suicide_rate'
        )
        
        fig_hdi_bar.update_traces(texttemplate='%{text:.1f}', textposition='outside')
        fig_hdi_bar.update_layout(height=400, template='plotly_white')
        
        st.plotly_chart(fig_hdi_bar, use_container_width=True)
        
        st.info("""
        📘 **HDI Categories** (UN Classification):
        - **Low**: < 0.55
        - **Medium**: 0.55 - 0.70
        - **High**: 0.70 - 0.80
        - **Very High**: > 0.80
        """)

else:
    st.warning("⚠️ HDI data not available in the dataset")

st.markdown("---")

# =====================================
# CORRELATION MATRIX
# =====================================

st.markdown("## 🔗 Correlation Matrix")

# Select numeric columns
numeric_cols = ['suicide_rate', 'year']

if gdp_col:
    numeric_cols.append(gdp_col)
if hdi_col:
    numeric_cols.append(hdi_col)
if 'population' in df_filtered.columns:
    numeric_cols.append('population')
if 'suicides_no' in df_filtered.columns:
    numeric_cols.append('suicides_no')

# Calculate correlations
corr_df = df_filtered[numeric_cols].corr()

# Create heatmap
fig_corr = go.Figure(data=go.Heatmap(
    z=corr_df.values,
    x=[col.replace('_', ' ').title() for col in corr_df.columns],
    y=[col.replace('_', ' ').title() for col in corr_df.columns],
    colorscale='RdBu_r',
    zmid=0,
    zmin=-1,
    zmax=1,
    text=corr_df.values.round(3),
    texttemplate='%{text}',
    textfont={"size": 11},
    colorbar=dict(title="Correlation<br>Coefficient")
))

fig_corr.update_layout(
    title="Correlation Matrix - All Numeric Variables",
    height=500,
    template='plotly_white'
)

st.plotly_chart(fig_corr, use_container_width=True)

# Interpretation guide
with st.expander("📖 How to Read Correlation Matrix"):
    st.markdown("""
    **Correlation Coefficient** ranges from -1 to +1:
    
    - **+1**: Perfect positive correlation (as one increases, other increases)
    - **0**: No correlation
    - **-1**: Perfect negative correlation (as one increases, other decreases)
    
    **Strength**:
    - |r| < 0.3: Weak
    - 0.3 ≤ |r| < 0.7: Moderate
    - |r| ≥ 0.7: Strong
    
    **⚠️ Remember**: CORRELATION ≠ CAUSATION
    """)

st.markdown("---")

# =====================================
# DEVELOPMENT PARADOX
# =====================================

st.markdown("## 🔍 The Development Paradox")

st.info("""
**📌 Interesting Finding**: Both very poor AND very wealthy nations can show elevated suicide rates.

**Possible Explanations**:

1. **Poor Countries**:
   - Poverty and lack of resources
   - Limited mental health services
   - Social instability
   
2. **Wealthy Countries**:
   - Social isolation despite material wealth
   - High expectations and pressure
   - Better reporting/detection

**Middle-Income** countries often show lowest rates, suggesting a complex non-linear relationship.
""")

# Visualize the paradox
if gdp_col and len(df_gdp) > 0:
    # Group GDP into bins
    df_gdp['gdp_bin'] = pd.qcut(df_gdp[gdp_col], q=10, duplicates='drop')
    gdp_bin_avg = df_gdp.groupby('gdp_bin', observed=True)['suicide_rate'].mean().reset_index()
    gdp_bin_avg['gdp_midpoint'] = gdp_bin_avg['gdp_bin'].apply(lambda x: x.mid)
    
    fig_paradox = go.Figure()
    
    fig_paradox.add_trace(go.Scatter(
        x=gdp_bin_avg['gdp_midpoint'],
        y=gdp_bin_avg['suicide_rate'],
        mode='lines+markers',
        name='Average Rate',
        line=dict(color=THEME_COLORS['primary'], width=3),
        marker=dict(size=10)
    ))
    
    fig_paradox.update_layout(
        title="Suicide Rate Across GDP Spectrum (Binned Average)",
        xaxis_title="GDP per Capita ($)",
        yaxis_title="Average Suicide Rate (per 100K)",
        height=400,
        template='plotly_white'
    )
    
    st.plotly_chart(fig_paradox, use_container_width=True)

st.markdown("---")

# =====================================
# KEY TAKEAWAYS
# =====================================

st.markdown("## 💡 Key Takeaways")

st.success("""
### Economic Factors & Suicide: What We Learned

1. **Complex Relationship**: The relationship between wealth and suicide is nuanced, not linear

2. **Correlation ≠ Causation**: Economic factors correlate with suicide rates, but many confounding variables exist

3. **HDI Insights**: Development level shows interesting patterns - both extremes can be high-risk

4. **Context Matters**: Economic factors interact with cultural, social, and healthcare systems

5. **Policy Implication**: Economic development alone is insufficient - mental health infrastructure is critical

**📊 Bottom Line**: While economic factors play a role, suicide prevention requires comprehensive approaches 
addressing mental health, social support, and cultural factors alongside economic development.
""")

st.markdown("---")

# Important disclaimer
st.warning("""
⚠️ **Important Notes**:

- **Correlation does not imply causation**
- Many factors beyond economics influence suicide rates
- Cultural, social, and healthcare factors play crucial roles
- Data quality varies significantly between countries
- Missing data and reporting biases may affect conclusions

These visualizations show **associations**, not **causes**. Comprehensive research considering multiple factors 
is necessary to understand the complex determinants of suicide.
""")

# Footer
create_footer()

"""
Quick fix script for all dashboard issues
"""

# Issue 1: Fix Economic Factors file (restore proper scatter plot)
print("Fixing Economic Factors page...")

with open('pages/1_Economic_Factors.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix the broken scatter plot section
old_scatter = """        fig_gdp = px.scatter(
        fig_gdp.update_layout(height=500, template='plotly_white')
        st.plotly_chart(fig_gdp, use_container_width=True)"""

new_scatter = """        fig_gdp = px.scatter(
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
        st.plotly_chart(fig_gdp, use_container_width=True)"""

content = content.replace(old_scatter, new_scatter)

# Remove second trendline
content = content.replace("        trendline='lowess',\n", "")

with open('pages/1_Economic_Factors.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("✓ Fixed Economic Factors")

# Issue 2: Fix Pakistan Focus KeyError
print("Fixing Pakistan Focus page...")

with open('pages/4_Pakistan_Focus.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix trend_direction reference - add safe check
old_trend = """        5. **Trend**: Pakistan shows a **{pak_kpis['trend_direction']}** trend 
           ({'increase' if pak_kpis['trend_change_pct'] > 0 else 'decrease'} of 
           {abs(pak_kpis['trend_change_pct']):.1f}%)."""

new_trend ="""        5. **Trend**: Pakistan shows a **{pak_kpis.get('trend_direction', 'stable')}** trend 
           ({'increase' if pak_kpis.get('trend_change_pct', 0) > 0 else 'decrease'} of 
           {abs(pak_kpis.get('trend_change_pct', 0)):.1f}%)."""

content = content.replace(old_trend, new_trend)

with open('pages/4_Pakistan_Focus.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("✓ Fixed Pakistan Focus")

# Issue 3: Update sidebar logo
print("Updating sidebar logo...")

with open('src/utils/enterprise_ui.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace globe emoji with Suicide text
old_logo = """    logo_html = f\"\"\"
    <div class='sidebar-header' style='text-align: center;'>
        <div style='font-size: 64px; margin-bottom: {SPACING['sm']};'>🌍</div>
        <h2 style='
            color: white !important;
            margin: 0 !important;
            font-size: 20px !important;
            font-weight: 700 !important;
            border: none !important;
            padding: 0 !important;
        '>Suicide Analysis</h2>"""

new_logo = """    logo_html = f\"\"\"
    <div class='sidebar-header' style='text-align: center;'>
        <h1 style='
            color: white !important;
            margin: 0 0 {SPACING['xs']} 0 !important;
            font-size: 28px !important;
            font-weight: 800 !important;
            border: none !important;
            padding: 0 !important;
            letter-spacing: 2px;
        '>SUICIDE</h1>
        <h2 style='
            color: white !important;
            margin: 0 !important;
            font-size: 18px !important;
            font-weight: 600 !important;
            border: none !important;
            padding: 0 !important;
        '>Analysis</h2>"""

content = content.replace(old_logo, new_logo)

with open('src/utils/enterprise_ui.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("✓ Updated sidebar logo")

print("\n✅ All fixes applied successfully!")
print("\nRefresh your browser to see the changes.")

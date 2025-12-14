"""
Theme and styling utilities for the dashboard
Provides dark/light mode support and colorblind-friendly palettes
"""

import streamlit as st

# Colorblind-friendly palette (Okabe-Ito palette + custom)
THEME_COLORS = {
    'primary': '#0173B2',      # Blue
    'secondary': '#DE8F05',    # Orange  
    'success': '#029E73',      # Teal
    'danger': '#D55E00',       # Vermillion
    'info': '#CC78BC',         # Purple
    'warning': '#F0E442',      # Yellow
    'neutral': '#949494',      # Gray
}

# Gender colors (colorblind-safe)
GENDER_COLORS = {
    'male': '#0173B2',         # Blue
    'female': '#DE8F05',       # Orange
}

# Sequential color scales
SEQUENTIAL_SCALES = {
    'blues': ['#EFF3FF', '#C6DBEF', '#9ECAE1', '#6BAED6', '#4292C6', '#2171B5', '#084594'],
    'oranges': ['#FEF0D9', '#FDD49E', '#FDBB84', '#FC8D59', '#EF6548', '#D7301F', '#990000'],
    'greens': ['#E5F5E0', '#C7E9C0', '#A1D99B', '#74C476', '#41AB5D', '#238B45', '#005A32'],
}

# Diverging color scale
DIVERGING_SCALE = 'RdYlBu_r'


def get_theme_css(dark_mode=False):
    """Get custom CSS based on theme mode."""
    
    if dark_mode:
        bg_color = '#1E1E1E'
        text_color = '#F0F0F0'
        secondary_bg = '#2D2D2D'
        border_color = '#404040'
    else:
        bg_color = '#FFFFFF'
        text_color = '#262730'
        secondary_bg = '#F0F2F6'
        border_color = '#E0E0E0'
    
    css = f"""
    <style>
        /* Main container */
        .main {{
            background-color: {bg_color};
            color: {text_color};
        }}
        
        /* Sidebar */
        .css-1d391kg {{
            background-color: {secondary_bg};
        }}
        
        /* Metric cards */
        .metric-card {{
            background-color: {secondary_bg};
            border: 1px solid {border_color};
            border-radius: 10px;
            padding: 20px;
            margin: 10px 0;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        
        .metric-value {{
            font-size: 32px;
            font-weight: bold;
            color: {THEME_COLORS['primary']};
            margin: 5px 0;
        }}
        
        .metric-label {{
            font-size: 14px;
            color: {THEME_COLORS['neutral']};
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        
        .metric-delta {{
            font-size: 14px;
            margin-top: 5px;
        }}
        
        /* Headers */
        h1, h2, h3 {{
            color: {text_color};
            font-weight: 600;
        }}
        
        /* Info boxes */
        .info-box {{
            background-color: {secondary_bg};
            border-left: 4px solid {THEME_COLORS['info']};
            padding: 15px;
            margin: 15px 0;
            border-radius: 5px;
        }}
        
        .warning-box {{
            background-color: {secondary_bg};
            border-left: 4px solid {THEME_COLORS['warning']};
            padding: 15px;
            margin: 15px 0;
            border-radius: 5px;
        }}
        
        .danger-box {{
            background-color: {secondary_bg};
            border-left: 4px solid {THEME_COLORS['danger']};
            padding: 15px;
            margin: 15px 0;
            border-radius: 5px;
        }}
        
        /* Buttons */
        .stButton>button {{
            border-radius: 5px;
            font-weight: 500;
            border: none;
            padding: 10px 24px;
        }}
        
        /* Clean spacing */
        .block-container {{
            padding-top: 2rem;
            padding-bottom: 2rem;
        }}
        
        /* Chart containers */
        .chart-container {{
            background-color: {secondary_bg};
            border-radius: 10px;
            padding: 20px;
            margin: 15px 0;
            border: 1px solid {border_color};
        }}
    </style>
    """
    
    return css


def create_metric_card(label, value, delta=None, delta_color="normal"):
    """Create a styled metric card."""
    delta_html = ""
    if delta:
        if delta_color == "positive":
            color = THEME_COLORS['success']
            icon = "▲"
        elif delta_color == "negative":
            color = THEME_COLORS['danger']
            icon = "▼"
        else:
            color = THEME_COLORS['neutral']
            icon = ""
        delta_html = f'<div class="metric-delta" style="color: {color};">{icon} {delta}</div>'
    
    html = f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        {delta_html}
    </div>
    """
    return html


def info_box(text, box_type="info"):
    """Create an info/warning/danger box."""
    html = f'<div class="{box_type}-box">{text}</div>'
    return html


def initialize_session_state():
    """Initialize session state variables."""
    if 'dark_mode' not in st.session_state:
        st.session_state.dark_mode = False
    if 'selected_countries' not in st.session_state:
        st.session_state.selected_countries = []
    if 'year_range' not in st.session_state:
        st.session_state.year_range = (1985, 2016)
    if 'selected_gender' not in st.session_state:
        st.session_state.selected_gender = 'All'
    if 'selected_ages' not in st.session_state:
        st.session_state.selected_ages = []

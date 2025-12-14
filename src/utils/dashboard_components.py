"""
Dashboard Components - Green Theme (Dribbble Style)
Modern components matching the Dribbble dashboard design reference
"""

import streamlit as st

# ============================================================================
# GREEN/TEAL COLOR PALETTE (Dribbble Style)
# ============================================================================

GREEN_THEME = {
    # Primary Green Shades
    'green_900': '#064e3b',
    'green_800': '#065f46',
    'green_700': '#047857',
    'green_600': '#059669',
    'green_500': '#10b981',
    'green_400': '#34d399',
    'green_300': '#6ee7b7',
    
    # Teal Accents
    'teal_700': '#0f766e',
    'teal_600': '#0d9488',
    'teal_500': '#14b8a6',
    'teal_400': '#2dd4bf',
    
    # Neutrals
    'gray_900': '#111827',
    'gray_800': '#1f2937',
    'gray_700': '#374151',
    'gray_600': '#4b5563',
    'gray_500': '#6b7280',
    'gray_400': '#9ca3af',
    'gray_300': '#d1d5db',
    'gray_200': '#e5e7eb',
    'gray_100': '#f3f4f6',
    'gray_50': '#f9fafb',
    
    # Backgrounds
    'bg_main': '#f9fafb',
    'bg_card': '#ffffff',
    'bg_sidebar': '#ffffff',
    
    # Semantic
    'success': '#10b981',
    'warning': '#f59e0b',
    'error': '#ef4444',
    'info': '#3b82f6',
}


def create_green_kpi_card(label, value, trend=None, trend_positive=True, icon=None):
    """
    Create a green-themed KPI card matching Dribbble style
    
    Args:
        label: Card label text
        value: Main value to display
        trend: Optional trend text (e.g., "↑ 12% from last month")
        trend_positive: Whether trend is positive (green) or negative (red)
        icon: Optional emoji icon
    """
    
    trend_color = GREEN_THEME['success'] if trend_positive else GREEN_THEME['error']
    icon_html = f"<span style='font-size: 24px; margin-right: 12px;'>{icon}</span>" if icon else ""
    
    card_html = f"""
    <div style='
        background: {GREEN_THEME['green_600']};
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.12), 0 1px 2px rgba(0,0,0,0.08);
        transition: all 0.3s ease;
        margin-bottom: 16px;
        position: relative;
        overflow: hidden;
    '>
        <!-- Decorative gradient overlay -->
        <div style='
            position: absolute;
            top: -50px;
            right: -50px;
            width: 150px;
            height: 150px;
            background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
            pointer-events: none;
        '></div>
        
        <div style='position: relative; z-index: 1;'>
            <div style='
                display: flex;
                align-items: center;
                justify-content: space-between;
                margin-bottom: 16px;
            '>
                <p style='
                    margin: 0;
                    font-size: 14px;
                    font-weight: 500;
                    color: rgba(255,255,255,0.9);
                    text-transform: uppercase;
                    letter-spacing: 0.5px;
                '>{label}</p>
                {f"<div style='background: rgba(255,255,255,0.2); border-radius: 50%; width: 32px; height: 32px; display: flex; align-items: center; justify-content: center;'>{icon}</div>" if icon else ""}
            </div>
            
            <div style='
                font-size: 48px;
                font-weight: 700;
                color: white;
                line-height: 1;
                margin-bottom: 12px;
            '>{value}</div>
            
            {f"<div style='font-size: 14px; color: rgba(255,255,255,0.8); font-weight: 500;'>{trend}</div>" if trend else ""}
        </div>
    </div>
    """
    
    return card_html


def create_white_card_container(title, content, icon=None):
    """
    Create a white card container for charts/content
    
    Args:
        title: Card title
        content: Streamlit content to display
        icon: Optional emoji icon for title
    """
    
    icon_html = f"{icon} " if icon else ""
    
    st.markdown(f"""
    <div style='
        background: white;
        border-radius: 12px;
        padding: 24px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.12), 0 1px 2px rgba(0,0,0,0.08);
        margin-bottom: 24px;
        transition: all 0.3s ease;
    '>
        <h3 style='
            margin: 0 0 20px 0;
            font-size: 18px;
            font-weight: 600;
            color: {GREEN_THEME['gray_900']};
        '>{icon_html}{title}</h3>
    </div>
    """, unsafe_allow_html=True)


def inject_green_theme_css():
    """
    Inject the complete green theme CSS matching Dribbble design
    """
    
    css = f"""
    <style>
    /* ========================================
       GLOBAL STYLES - GREEN THEME
       ======================================== */
    
    * {{
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', sans-serif;
    }}
    
    .stApp {{
        background-color: {GREEN_THEME['bg_main']} !important;
    }}
    
    .main .block-container {{
        background-color: {GREEN_THEME['bg_main']} !important;
        padding: 2rem 2.5rem !important;
        max-width: 100% !important;
    }}
    
    /* ========================================
       SIDEBAR - CLEAN WHITE THEME
       ======================================== */
    
    section[data-testid="stSidebar"] {{
        background-color: {GREEN_THEME['bg_sidebar']} !important;
        border-right: 1px solid {GREEN_THEME['gray_200']} !important;
        box-shadow: none !important;
    }}
    
    section[data-testid="stSidebar"] > div:first-child {{
        background-color: {GREEN_THEME['bg_sidebar']} !important;
        padding: 24px 16px !important;
    }}
    
    /* Sidebar section headers */
    section[data-testid="stSidebar"] h3 {{
        color: {GREEN_THEME['gray_500']} !important;
        font-size: 12px !important;
        font-weight: 600 !important;
        text-transform: uppercase !important;
        letter-spacing: 1px !important;
        margin: 24px 0 12px 0 !important;
        padding-left: 12px !important;
        border: none !important;
    }}
    
    /* Sidebar navigation links */
    section[data-testid="stSidebar"] a {{
        color: {GREEN_THEME['gray_700']} !important;
        background-color: transparent !important;
        border-radius: 8px !important;
        padding: 12px 16px !important;
        margin: 4px 0 !important;
        font-size: 15px !important;
        font-weight: 500 !important;
        transition: all 0.2s ease !important;
        display: flex !important;
        align-items: center !important;
    }}
    
    section[data-testid="stSidebar"] a:hover {{
        background-color: {GREEN_THEME['gray_100']} !important;
        color: {GREEN_THEME['gray_900']} !important;
        transform: none !important;
    }}
    
    /* Active sidebar link - GREEN */
    section[data-testid="stSidebar"] div[data-testid="stSidebarNav"] li[aria-selected="true"] a,
    section[data-testid="stSidebar"] div[data-testid="stSidebarNav"] li.active a {{
        background-color: {GREEN_THEME['green_600']} !important;
        color: white !important;
        font-weight: 600 !important;
        box-shadow: 0 2px 4px rgba(5, 150, 105, 0.2) !important;
    }}
    
    /* Sidebar labels and text */
    section[data-testid="stSidebar"] label {{
        color: {GREEN_THEME['gray_700']} !important;
        font-weight: 500 !important;
        font-size: 14px !important;
    }}
    
    section[data-testid="stSidebar"] p {{
        color: {GREEN_THEME['gray_600']} !important;
    }}
    
    /* ========================================
       TYPOGRAPHY
       ======================================== */
    
    .main h1 {{
        font-size: 32px !important;
        font-weight: 700 !important;
        color: {GREEN_THEME['gray_900']} !important;
        margin-bottom: 8px !important;
        line-height: 1.2 !important;
    }}
    
    .main h2 {{
        font-size: 20px !important;
        font-weight: 600 !important;
        color: {GREEN_THEME['gray_900']} !important;
        margin-top: 32px !important;
        margin-bottom: 16px !important;
    }}
    
    .main h3 {{
        font-size: 18px !important;
        font-weight: 600 !important;
        color: {GREEN_THEME['gray_900']} !important;
    }}
    
    .main p {{
        font-size: 14px !important;
        color: {GREEN_THEME['gray_600']} !important;
        line-height: 1.6 !important;
    }}
    
    /* ========================================
       CARDS & METRICS
       ======================================== */
    
    div[data-testid="stMetric"] {{
        background-color: white !important;
        border-radius: 12px !important;
        padding: 20px !important;
        box-shadow: 0 1px 3px rgba(0,0,0,0.12), 0 1px 2px rgba(0,0,0,0.08) !important;
        border-left: 4px solid {GREEN_THEME['green_600']} !important;
        transition: all 0.2s ease !important;
    }}
    
    div[data-testid="stMetric"]:hover {{
        box-shadow: 0 4px 6px rgba(0,0,0,0.1) !important;
        transform: translateY(-2px) !important;
    }}
    
    div[data-testid="stMetricValue"] {{
        font-size: 36px !important;
        font-weight: 700 !important;
        color: {GREEN_THEME['gray_900']} !important;
    }}
    
    div[data-testid="stMetricLabel"] {{
        font-size: 13px !important;
        font-weight: 500 !important;
        color: {GREEN_THEME['gray_600']} !important;
        text-transform: uppercase !important;
        letter-spacing: 0.5px !important;
    }}
    
    /* ========================================
       CHARTS
       ======================================== */
    
    div[data-testid="stPlotlyChart"] {{
        background-color: white !important;
        border-radius: 12px !important;
        padding: 20px !important;
        box-shadow: 0 1px 3px rgba(0,0,0,0.12), 0 1px 2px rgba(0,0,0,0.08) !important;
        margin: 16px 0 !important;
    }}
    
    /* ========================================
       BUTTONS - GREEN THEME
       ======================================== */
    
    .stButton button {{
        background: linear-gradient(135deg, {GREEN_THEME['green_600']} 0%, {GREEN_THEME['green_500']} 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 10px 24px !important;
        font-size: 14px !important;
        font-weight: 600 !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 2px 4px rgba(5, 150, 105, 0.2) !important;
    }}
    
    .stButton button:hover {{
        background: linear-gradient(135deg, {GREEN_THEME['green_700']} 0%, {GREEN_THEME['green_600']} 100%) !important;
        box-shadow: 0 4px 8px rgba(5, 150, 105, 0.3) !important;
        transform: translateY(-1px) !important;
    }}
    
    /* ========================================
       TABS - GREEN THEME
       ======================================== */
    
    .stTabs [data-baseweb="tab-list"] {{
        gap: 8px !important;
        background-color: transparent !important;
        padding: 0 !important;
        border-bottom: 2px solid {GREEN_THEME['gray_200']} !important;
    }}
    
    .stTabs [data-baseweb="tab"] {{
        background-color: transparent !important;
        border-radius: 0 !important;
        padding: 12px 20px !important;
        color: {GREEN_THEME['gray_600']} !important;
        font-size: 14px !important;
        font-weight: 500 !important;
        border-bottom: 2px solid transparent !important;
        margin-bottom: -2px !important;
    }}
    
    .stTabs [data-baseweb="tab"]:hover {{
        color: {GREEN_THEME['green_600']} !important;
    }}
    
    .stTabs [aria-selected="true"] {{
        color: {GREEN_THEME['green_600']} !important;
        font-weight: 600 !important;
        border-bottom: 2px solid {GREEN_THEME['green_600']} !important;
        background-color: transparent !important;
        box-shadow: none !important;
    }}
    
    /* ========================================
       ALERTS - GREEN THEME
       ======================================== */
    
    div[data-baseweb="notification"][kind="info"] {{
        background-color: {GREEN_THEME['gray_50']} !important;
        border-left: 4px solid {GREEN_THEME['green_600']} !important;
        color: {GREEN_THEME['gray_700']} !important;
    }}
    
    div[data-baseweb="notification"][kind="success"] {{
        background-color: #d1fae5 !important;
        border-left: 4px solid {GREEN_THEME['success']} !important;
        color: #065f46 !important;
    }}
    
    /* ========================================
       TABLES
       ======================================== */
    
    .dataframe {{
        border: none !important;
        border-radius: 8px !important;
        overflow: hidden !important;
    }}
    
    .dataframe thead th {{
        background-color: {GREEN_THEME['green_600']} !important;
        color: white !important;
        font-weight: 600 !important;
        font-size: 13px !important;
        padding: 12px !important;
        text-transform: uppercase !important;
        letter-spacing: 0.5px !important;
    }}
    
    .dataframe tbody tr:hover {{
        background-color: {GREEN_THEME['gray_50']} !important;
    }}
    
    /* ========================================
       HIDE STREAMLIT BRANDING
       ======================================== */
    
    #MainMenu {{visibility: hidden !important;}}
    footer {{visibility: hidden !important;}}
    header {{visibility: hidden !important;}}
    .stDeployButton {{display: none !important;}}
    
    </style>
    """
    
    st.markdown(css, unsafe_allow_html=True)

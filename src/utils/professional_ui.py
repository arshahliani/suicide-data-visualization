"""
Professional UI/UX styling following Nielsen's 10 Heuristics
Enhanced theme with header, footer, and modern design
"""

import streamlit as st

# Professional color scheme (Blue-Gray professional palette)
PROFESSIONAL_COLORS = {
    'primary_blue': '#1E3A8A',        # Deep professional blue
    'secondary_blue': '#3B82F6',      # Bright blue
    'accent_teal': '#06B6D4',         # Teal accent
    'bg_light_gray': '#F8FAFC',       # Light background
    'bg_medium_gray': '#E2E8F0',      # Medium gray
    'text_dark': '#1E293B',           # Dark text
    'text_light': '#64748B',          # Light text
    'success': '#10B981',             # Green
    'warning': '#F59E0B',             # Orange
    'danger': '#EF4444',              # Red
    'white': '#FFFFFF'
}

def inject_professional_css():
    """Inject modern professional CSS with Nielsen's heuristics in mind."""
    
    css = f"""
    <style>
    /* ========================================
       GLOBAL STYLES - Nielsen Heuristic #4: Consistency
       ======================================== */
    
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    * {{
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    }}
    
    /* Main container */
    .main {{
        background: linear-gradient(135deg, {PROFESSIONAL_COLORS['bg_light_gray']} 0%, {PROFESSIONAL_COLORS['bg_medium_gray']} 100%);
        padding-bottom: 60px;
    }}
    
    .block-container {{
        padding-top: 3rem;
        padding-bottom: 3rem;
        max-width: 1400px;
    }}
    
    /* ========================================
       SIDEBAR - Nielsen Heuristic #6: Recognition
       ======================================== */
    
    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, {PROFESSIONAL_COLORS['primary_blue']} 0%, #1E40AF 100%);
        padding-top: 2rem;
    }}
    
    [data-testid="stSidebar"] * {{
        color: {PROFESSIONAL_COLORS['white']} !important;
    }}
    
    /* Larger sidebar navigation text - Nielsen Heuristic #8: Aesthetic Design */
    [data-testid="stSidebar"] .css-17lntkn {{
        font-size: 20px !important;
        font-weight: 600 !important;
        padding: 12px 16px !important;
        margin: 8px 0 !important;
        border-radius: 8px !important;
        transition: all 0.3s ease !important;
    }}
    
    [data-testid="stSidebar"] .css-17lntkn:hover {{
        background-color: rgba(255, 255, 255, 0.1) !important;
        transform: translateX(5px);
    }}
    
    /* Sidebar headers */
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {{
        color: {PROFESSIONAL_COLORS['white']} !important;
        font-weight: 700 !important;
        margin-top: 1.5rem !important;
        font-size: 24px !important;
    }}
    
    /* ========================================
       BUTTONS - Nielsen Heuristic #7: Flexibility
       ======================================== */
    
    .stButton>button {{
        background: linear-gradient(135deg, {PROFESSIONAL_COLORS['secondary_blue']} 0%, {PROFESSIONAL_COLORS['accent_teal']} 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 12px 28px;
        font-size: 16px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        cursor: pointer;
    }}
    
    .stButton>button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
    }}
    
    .stButton>button:active {{
        transform: translateY(0);
    }}
    
    /* ========================================
       CARDS & METRICS - Nielsen Heuristic #1: Visibility
       ======================================== */
    
    [data-testid="stMetricValue"] {{
        font-size: 36px !important;
        font-weight: 700 !important;
        color: {PROFESSIONAL_COLORS['primary_blue']} !important;
    }}
    
    [data-testid="stMetricLabel"] {{
        font-size: 16px !important;
        font-weight: 600 !important;
        color: {PROFESSIONAL_COLORS['text_light']} !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }}
    
    div[data-testid="metric-container"] {{
        background: white;
        padding: 24px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        border-left: 4px solid {PROFESSIONAL_COLORS['secondary_blue']};
        transition: all 0.3s ease;
    }}
    
    div[data-testid="metric-container"]:hover {{
        transform: translateY(-4px);
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.12);
    }}
    
    /* ========================================
       HEADERS - Nielsen Heuristic #2: Match System & Real World
       ======================================== */
    
    h1 {{
        color: {PROFESSIONAL_COLORS['primary_blue']} !important;
        font-weight: 700 !important;
        font-size: 42px !important;
        margin-bottom: 0.5rem !important;
        line-height: 1.2 !important;
    }}
    
    h2 {{
        color: {PROFESSIONAL_COLORS['text_dark']} !important;
        font-weight: 600 !important;
        font-size: 32px !important;
        margin-top: 2rem !important;
        margin-bottom: 1rem !important;
    }}
    
    h3 {{
        color: {PROFESSIONAL_COLORS['text_dark']} !important;
        font-weight: 600 !important;
        font-size: 24px !important;
        margin-top: 1.5rem !important;
    }}
    
    /* ========================================
       TABS - Nielsen Heuristic #3: User Control
       ======================================== */
    
    .stTabs [data-baseweb="tab-list"] {{
        gap: 8px;
        background-color: white;
        padding: 8px;
        border-radius: 12px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
    }}
    
    .stTabs [data-baseweb="tab"] {{
        height: 50px;
        padding: 12px 24px;
        background-color: transparent;
        border-radius: 8px;
        color: {PROFESSIONAL_COLORS['text_light']};
        font-size: 16px;
        font-weight: 600;
        transition: all 0.3s ease;
    }}
    
    .stTabs [data-baseweb="tab"]:hover {{
        background-color: {PROFESSIONAL_COLORS['bg_light_gray']};
        color: {PROFESSIONAL_COLORS['primary_blue']};
    }}
    
    .stTabs [aria-selected="true"] {{
        background: linear-gradient(135deg, {PROFESSIONAL_COLORS['secondary_blue']} 0%, {PROFESSIONAL_COLORS['accent_teal']} 100%) !important;
        color: white !important;
    }}
    
    /* ========================================
       INFO/WARNING BOXES - Nielsen Heuristic #5: Error Prevention
       ======================================== */
    
    .stAlert {{
        border-radius: 12px;
        border-left: 4px solid;
        padding: 16px 20px;
        font-size: 15px;
        line-height: 1.6;
    }}
    
    div[data-baseweb="notification"][kind="info"] {{
        background-color: #EFF6FF;
        border-left-color: {PROFESSIONAL_COLORS['secondary_blue']};
    }}
    
    div[data-baseweb="notification"][kind="warning"] {{
        background-color: #FFF7ED;
        border-left-color: {PROFESSIONAL_COLORS['warning']};
    }}
    
    div[data-baseweb="notification"][kind="error"] {{
        background-color: #FEF2F2;
        border-left-color: {PROFESSIONAL_COLORS['danger']};
    }}
    
    div[data-baseweb="notification"][kind="success"] {{
        background-color: #F0FDF4;
        border-left-color: {PROFESSIONAL_COLORS['success']};
    }}
    
    /* ========================================
       INPUTS & FILTERS - Nielsen Heuristic #9: Help Users Recognize Errors
       ======================================== */
    
    .stSelectbox, .stMultiSelect, .stSlider {{
        margin-bottom: 1.5rem;
    }}
    
    [data-baseweb="select"] {{
        border-radius: 8px;
        font-size: 15px;
    }}
    
    /* ========================================
       DATAFRAMES - Nielsen Heuristic #10: Help & Documentation
       ======================================== */
    
    .dataframe {{
        border: none !important;
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
    }}
    
    .dataframe thead th {{
        background: linear-gradient(135deg, {PROFESSIONAL_COLORS['primary_blue']} 0%, #1E40AF 100%) !important;
        color: white !important;
        font-weight: 600 !important;
        padding: 12px !important;
        font-size: 14px !important;
    }}
    
    .dataframe tbody tr:nth-child(even) {{
        background-color: {PROFESSIONAL_COLORS['bg_light_gray']};
    }}
    
    .dataframe tbody tr:hover {{
        background-color: #DBEAFE !important;
    }}
    
    /* ========================================
       SCROLLBAR STYLING
       ======================================== */
    
    ::-webkit-scrollbar {{
        width: 10px;
        height: 10px;
    }}
    
    ::-webkit-scrollbar-track {{
        background: {PROFESSIONAL_COLORS['bg_light_gray']};
        border-radius: 5px;
    }}
    
    ::-webkit-scrollbar-thumb {{
        background: {PROFESSIONAL_COLORS['text_light']};
        border-radius: 5px;
    }}
    
    ::-webkit-scrollbar-thumb:hover {{
        background: {PROFESSIONAL_COLORS['primary_blue']};
    }}
    
    /* ========================================
       ANIMATIONS & TRANSITIONS
       ======================================== */
    
    @keyframes fadeIn {{
        from {{ opacity: 0; transform: translateY(20px); }}
        to {{ opacity: 1; transform: translateY(0); }}
    }}
    
    .main > div {{
        animation: fadeIn 0.5s ease-out;
    }}
    
    /* ========================================
       RESPONSIVE DESIGN
       ======================================== */
    
    @media (max-width: 768px) {{
        h1 {{ font-size: 32px !important; }}
        h2 {{ font-size: 24px !important; }}
        h3 {{ font-size: 20px !important; }}
        
        .block-container {{
            padding-left: 1rem;
            padding-right: 1rem;
        }}
    }}
    
    </style>
    """
    
    st.markdown(css, unsafe_allow_html=True)


def create_professional_header(title, subtitle=None):
    """Create professional page header."""
    
    header_html = f"""
    <div style='
        background: linear-gradient(135deg, {PROFESSIONAL_COLORS['primary_blue']} 0%, #1E40AF 100%);
        padding: 40px 30px;
        border-radius: 16px;
        margin-bottom: 30px;
        box-shadow: 0 8px 24px rgba(30, 58, 138, 0.2);
    '>
        <h1 style='
            color: white !important;
            margin: 0 !important;
            font-size: 48px !important;
            font-weight: 700 !important;
            text-shadow: 0 2px 4px rgba(0,0,0,0.1);
        '>{title}</h1>
        {f"<p style='color: rgba(255,255,255,0.9); font-size: 20px; margin-top: 12px; margin-bottom: 0;'>{subtitle}</p>" if subtitle else ""}
    </div>
    """
    
    st.markdown(header_html, unsafe_allow_html=True)


def create_professional_footer():
    """Create professional footer with contact information."""
    
    footer_html = f"""
    <div style='
        position: fixed;
        bottom: 0;
        left: 0;
        right: 0;
        background: linear-gradient(135deg, {PROFESSIONAL_COLORS['primary_blue']} 0%, #1E40AF 100%);
        color: white;
        padding: 16px 30px;
        font-size: 14px;
        box-shadow: 0 -4px 12px rgba(0, 0, 0, 0.1);
        z-index: 999;
        display: flex;
        justify-content: space-between;
        align-items: center;
    '>
        <div>
            <strong>Global Suicide Analysis Dashboard</strong> | 
            Built with Python & Streamlit
        </div>
        <div style='text-align: right;'>
            📧 <a href='mailto:arehman.bscs23seecs@seecs.edu.pk' style='color: white; text-decoration: none;'>
                arehman.bscs23seecs@seecs.edu.pk
            </a> | 
            📱 <a href='https://wa.me/923003701066' style='color: white; text-decoration: none;' target='_blank'>
                +92 300 3701066
            </a>
        </div>
    </div>
    """
    
    st.markdown(footer_html, unsafe_allow_html=True)

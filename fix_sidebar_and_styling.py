"""
Comprehensive fix for sidebar visibility and consistent styling across all pages
"""

import os
import re

# Issue 1: Fix sidebar navigation link colors in enterprise_ui.py
print("1. Fixing sidebar navigation visibility...")

with open('src/utils/enterprise_ui.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix the sidebar link styling - ensure proper color and visibility
old_sidebar_links = """    [data-testid="stSidebar"] a {{
        color: {PRIMARY_COLORS['primary_200']} !important;
        text-decoration: none !important;
        display: block !important;
        padding: {SPACING['md']} {SPACING['lg']} !important;
        margin: {SPACING['sm']} 0 !important;
        border-radius: 8px !important;
        font-size: 18px !important;
        font-weight: 600 !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        position: relative !important;
        overflow: hidden !important;
    }}"""

new_sidebar_links = """    [data-testid="stSidebar"] a {{
        color: rgba(255, 255, 255, 0.95) !important;
        text-decoration: none !important;
        display: block !important;
        padding: {SPACING['md']} {SPACING['lg']} !important;
        margin: {SPACING['sm']} 0 !important;
        border-radius: 8px !important;
        font-size: 18px !important;
        font-weight: 600 !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        position: relative !important;
        overflow: hidden !important;
        background: rgba(255, 255, 255, 0.05) !important;
    }}"""

content = content.replace(old_sidebar_links, new_sidebar_links)

with open('src/utils/enterprise_ui.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("✓ Fixed sidebar navigation colors")

# Issue 2: Update all page files to use enterprise UI properly
print("\n2. Updating all page files...")

pages = [
    'pages/1_Economic_Factors.py',
    'pages/2_Distribution_Analysis.py',
    'pages/3_Demographics.py',
    'pages/4_Pakistan_Focus.py',
    'pages/5_Key_Findings.py'
]

for page_file in pages:
    print(f"\n   Processing {page_file}...")
    
    with open(page_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Ensure enterprise_css is injected
    if 'inject_enterprise_css()' not in content:
        # Add after page config
        content = content.replace(
            'initial_sidebar_state="expanded"\n)',
            'initial_sidebar_state="expanded"\n)\n\n# Apply enterprise CSS\ninject_enterprise_css()\n'
        )
        print(f"   ✓ Added inject_enterprise_css()")
    
    # Add sidebar logo if not present
    if 'create_sidebar_logo()' not in content:
        # Find where sidebar starts (after st.sidebar)
        if 'st.sidebar' in content:
            # Add at the beginning of sidebar section
            content = re.sub(
                r'(st\.sidebar.*?title|st\.sidebar.*?markdown)',
                r'create_sidebar_logo()\n\n\1',
                content,
                count=1
            )
            print(f"   ✓ Added create_sidebar_logo()")
    
    # Add footer at the end if not present
    if 'create_footer()' not in content:
        # Add before the last line or at the very end
        content = content.rstrip() + '\n\n# Footer\ncreate_footer()\n'
        print(f"   ✓ Added create_footer()")
    
    with open(page_file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"   ✓ Completed {page_file}")

print("\n✅ All pages updated!")
print("\nChanges made:")
print("  • Sidebar links now visible (white text, subtle background)")
print("  • All pages have enterprise CSS")
print("  • All pages have sidebar logo")
print("  • All pages have footer")
print("\nRefresh your browser to see the changes!")

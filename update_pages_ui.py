"""
Batch update all page files with enterprise UI imports
"""

page_files = [
    "pages/1_Economic_Factors.py",
    "pages/2_Distribution_Analysis.py",
    "pages/3_Demographics.py",
    "pages/4_Pakistan_Focus.py",
    "pages/5_Key_Findings.py"
]

enterprise_imports = """import sys
sys.path.append('src')

from utils.enterprise_ui import (
    inject_enterprise_css,
    create_page_header,
    create_kpi_card,
    create_footer,
    create_sidebar_logo,
    create_section_divider,
    get_plotly_theme
)
"""

for page_file in page_files:
    try:
        with open(page_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check if already updated
        if 'enterprise_ui' in content:
            print(f"✓ {page_file} already has enterprise UI imports")
            continue
        
        # Find the imports section
        if 'import sys' in content:
            # Replace existing sys.path.append section
            lines = content.split('\n')
            new_lines = []
            skip_until_blank = False
            
            for i, line in enumerate(lines):
                if 'sys.path.append' in line:
                    # Start skipping old imports
                    skip_until_blank = True
                    new_lines.append(enterprise_imports)
                    continue
                
                if skip_until_blank:
                    if line.strip() == '' or (not line.startswith('from') and not line.startswith('import')):
                        skip_until_blank = False
                        new_lines.append(line)
                    continue
                        
                new_lines.append(line)
            
            content = '\n'.join(new_lines)
        
        # Add enterprise CSS injection after page config
        if 'inject_enterprise_css()' not in content:
            content = content.replace(
                'initial_sidebar_state="expanded"\n)',
                'initial_sidebar_state="expanded"\n)\n\n# Apply enterprise CSS\ninject_enterprise_css()\n'
            )
        
        # Save updated file
        with open(page_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"✓ Updated {page_file}")
        
    except Exception as e:
        print(f"✗ Error updating {page_file}: {e}")

print("\n✅ Batch update complete!")

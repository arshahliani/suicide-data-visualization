"""
Rename page files to remove emojis
"""
import os

pages_dir = "pages"

renames = {
    "2_💰_Economic_Factors.py": "1_Economic_Factors.py",
    "2_📦_Distribution_Analysis.py": "2_Distribution_Analysis.py",
    "3_👥_Demographics.py": "3_Demographics.py",
    "4_🇵🇰_Pakistan_Focus.py": "4_Pakistan_Focus.py",
    "5_📊_Key_Findings.py": "5_Key_Findings.py"
}

for old_name, new_name in renames.items():
    old_path = os.path.join(pages_dir, old_name)
    new_path = os.path.join(pages_dir, new_name)
    
    if os.path.exists(old_path):
        try:
            os.rename(old_path, new_path)
            print(f"✓ Renamed: {old_name} → {new_name}")
        except Exception as e:
            print(f"✗ Error renaming {old_name}: {e}")
    else:
        print(f"⚠ File not found: {old_name}")

print("\n✅ Page renaming complete!")

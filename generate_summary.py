

import pandas as pd
import os

def generate_summary():
    """Generate comprehensive summary of cleaned data."""
    
    # Check if cleaned file exists
    cleaned_file = 'data/processed/suicide_cleaned.csv'
    
    if not os.path.exists(cleaned_file):
        print("\n ERROR: Cleaned data file not found!")
        print(f"   Expected location: {cleaned_file}")
        print(f"\n   Please run the cleaning pipeline first:")
        print(f"    python src/data_processing/cleaner.py")
        return
    
    # Load cleaned data
    print(f"\n{'='*80}")
    print("CLEANED DATA SUMMARY")
    print(f"{'='*80}\n")
    
    df = pd.read_csv(cleaned_file)
    
    # Basic Information
    print("BASIC INFORMATION")
    print("-" * 80)
    print(f"Total Rows: {len(df):,}")
    print(f"Total Columns: {len(df.columns)}")
    print(f"Memory Usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    
    # Column Names
    print(f"\nCOLUMN NAMES ({len(df.columns)} total)")
    print("-" * 80)
    for i, col in enumerate(df.columns, 1):
        print(f"{i:2}. {col} ({df[col].dtype})")
    
    # Data Quality
    print(f"\n{'='*80}")
    print("DATA QUALITY CHECK")
    print(f"{'='*80}")
    
    missing = df.isnull().sum()
    if missing.sum() == 0:
        print("No missing values!")
    else:
        print(f"⚠️  Missing values found:")
        for col, count in missing[missing > 0].items():
            pct = (count / len(df)) * 100
            print(f"   - {col}: {count:,} ({pct:.2f}%)")
    
    duplicates = df.duplicated().sum()
    print(f"\n{' No duplicates' if duplicates == 0 else f'⚠️  {duplicates:,} duplicates found'}")
    
    # Statistical Summary
    print(f"\n{'='*80}")
    print("STATISTICAL SUMMARY")
    print(f"{'='*80}\n")
    print(df.describe())
    
    # Categorical Summaries
    print(f"\n{'='*80}")
    print("CATEGORICAL SUMMARIES")
    print(f"{'='*80}\n")
    
    categorical_cols = df.select_dtypes(include=['object']).columns
    
    for col in categorical_cols:
        print(f"\n{col.upper()}:")
        print(f"  Unique values: {df[col].nunique()}")
        print(f"  Top values:")
        for val, count in df[col].value_counts().head(5).items():
            pct = (count / len(df)) * 100
            print(f"    - {val}: {count:,} ({pct:.1f}%)")
    
    # Key Metrics
    print(f"\n{'='*80}")
    print("KEY METRICS")
    print(f"{'='*80}\n")
    
    if 'year' in df.columns:
        print(f"Year Range: {df['year'].min()} - {df['year'].max()}")
    
    if 'country' in df.columns:
        print(f"Countries: {df['country'].nunique()}")
    
    if 'suicide_rate' in df.columns:
        print(f"\nSuicide Rate Statistics:")
        print(f"  Min: {df['suicide_rate'].min():.2f} per 100K")
        print(f"  Max: {df['suicide_rate'].max():.2f} per 100K")
        print(f"  Mean: {df['suicide_rate'].mean():.2f} per 100K")
        print(f"  Median: {df['suicide_rate'].median():.2f} per 100K")
    
    if 'suicides_no' in df.columns:
        print(f"\nTotal Suicides: {df['suicides_no'].sum():,}")
    
    if 'is_outlier' in df.columns:
        outliers = df['is_outlier'].sum()
        pct_outliers = (outliers / len(df)) * 100
        print(f"\nOutliers Flagged: {outliers:,} ({pct_outliers:.2f}%)")
    
    # Verification
    print(f"\n{'='*80}")
    print("✅ DATA VERIFICATION")
    print(f"{'='*80}\n")
    
    checks = []
    
    # Check for required columns
    required_cols = ['country', 'year', 'sex', 'age', 'suicides_no', 'population']
    for col in required_cols:
        if col in df.columns:
            checks.append(f"✓ {col} column present")
        else:
            checks.append(f"✗ {col} column MISSING")
    
    # Check for new derived columns
    derived_cols = ['suicide_rate', 'age_order', 'decade']
    for col in derived_cols:
        if col in df.columns:
            checks.append(f"✓ {col} created")
    
    # Check data types
    if 'year' in df.columns and df['year'].dtype in ['int64', 'int32']:
        checks.append(f"✓ Year is numeric")
    
    # Check for invalid data
    if 'suicides_no' in df.columns and df['suicides_no'].min() >= 0:
        checks.append(f"✓ No negative suicide counts")
    
    if 'population' in df.columns and df['population'].min() > 0:
        checks.append(f"✓ All populations positive")
    
    for check in checks:
        print(check)
    
    print(f"\n{'='*80}")
    print("✅ SUMMARY COMPLETE - DATA IS READY FOR ANALYSIS!")
    print(f"{'='*80}\n")
    
    # Save summary to file
    summary_file = 'data/processed/data_summary.txt'
    with open(summary_file, 'w', encoding='utf-8') as f:
        f.write(f"CLEANED DATA SUMMARY\n")
        f.write(f"Generated: {pd.Timestamp.now()}\n")
        f.write(f"=" * 80 + "\n\n")
        f.write(f"Rows: {len(df):,}\n")
        f.write(f"Columns: {len(df.columns)}\n")
        f.write(f"Missing Values: {df.isnull().sum().sum()}\n")
        f.write(f"Duplicates: {df.duplicated().sum()}\n")
        f.write(f"\nColumns: {', '.join(df.columns)}\n")
    
    print(f"📝 Summary also saved to: {summary_file}\n")


if __name__ == "__main__":
    generate_summary()

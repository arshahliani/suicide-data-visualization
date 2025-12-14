"""
Comprehensive Data Cleaning Pipeline for Suicide Dataset
Handles missing values, duplicates, standardization, and feature engineering
Generates detailed before/after documentation
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple
import os
from datetime import datetime


class SuicideDataCleaner:
    """
    Comprehensive data cleaning pipeline for suicide dataset.
    Documents all transformations with before/after metrics.
    """
    
    def __init__(self):
        self.cleaning_log = []
        self.before_stats = {}
        self.after_stats = {}
    
    def load_data(self, filepath: str) -> pd.DataFrame:
        """Load raw data and log initial state."""
        print(f"\n{'='*70}")
        print(f"LOADING DATA FROM: {filepath}")
        print(f"{'='*70}")
        
        df = pd.read_csv(filepath)
        
        self.log_step(
            "Initial Load", 
            before=f"Shape: {df.shape}\nColumns: {list(df.columns)}",
            after="Data loaded successfully"
        )
        
        print(f"✓ Loaded {len(df):,} rows and {len(df.columns)} columns")
        return df
    
    def analyze_before_state(self, df: pd.DataFrame) -> Dict:
        """Analyze and store the initial state of data."""
        print(f"\n{'='*70}")
        print("ANALYZING INITIAL DATA STATE")
        print(f"{'='*70}")
        
        stats = {
            'total_rows': len(df),
            'total_columns': len(df.columns),
            'columns': list(df.columns),
            'dtypes': df.dtypes.to_dict(),
            'missing_values': df.isnull().sum().to_dict(),
            'duplicates': df.duplicated().sum(),
            'memory_usage': df.memory_usage(deep=True).sum() / 1024**2  # MB
        }
        
        # Categorical analysis
        categorical_cols = df.select_dtypes(include=['object']).columns
        stats['categorical_unique'] = {col: df[col].nunique() for col in categorical_cols}
        
        # Numeric analysis
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        stats['numeric_stats'] = df[numeric_cols].describe().to_dict()
        
        self.before_stats = stats
        
        print(f"\nInitial Statistics:")
        print(f"   - Total Rows: {stats['total_rows']:,}")
        print(f"   - Total Columns: {stats['total_columns']}")
        print(f"   - Missing Values: {sum(stats['missing_values'].values()):,}")
        print(f"   - Duplicate Rows: {stats['duplicates']:,}")
        print(f"   - Memory Usage: {stats['memory_usage']:.2f} MB")
        
        return stats
    
    def handle_missing_values(self, df: pd.DataFrame) -> pd.DataFrame:
        """Handle missing values with documented strategy."""
        print(f"\n{'='*70}")
        print("STEP 1: HANDLING MISSING VALUES")
        print(f"{'='*70}")
        
        before_missing = df.isnull().sum()
        before_rows = len(df)
        
        # Identify columns with missing values
        missing_cols = before_missing[before_missing > 0]
        
        if len(missing_cols) == 0:
            print("✓ No missing values found!")
            return df
        
        print(f"\nColumns with missing values:")
        for col, count in missing_cols.items():
            pct = (count / len(df)) * 100
            print(f"   - {col}: {count:,} ({pct:.2f}%)")
        
        # Strategy 1: Drop rows with missing critical fields
        critical_cols = ['country', 'year', 'sex', 'age']
        critical_missing = [col for col in critical_cols if col in df.columns and df[col].isnull().any()]
        
        if critical_missing:
            print(f"\nDropping rows with missing critical fields: {critical_missing}")
            df = df.dropna(subset=critical_missing)
        
        # Strategy 2: Fill HDI with country median
        if 'HDI for year' in df.columns:
            hdi_col = 'HDI for year'
        elif 'HDI' in df.columns:
            hdi_col = 'HDI'
        else:
            hdi_col = None
            
        if hdi_col and df[hdi_col].isnull().any():
            print(f"\nFilling {hdi_col} with country median")
            df[hdi_col] = df.groupby('country')[hdi_col].transform(
                lambda x: x.fillna(x.median())
            )
        
        # Strategy 3: Fill GDP with country-year mean
        gdp_cols = [col for col in df.columns if 'gdp' in col.lower()]
        for gdp_col in gdp_cols:
            if df[gdp_col].isnull().any():
                print(f"🔧 Filling {gdp_col} with country-year mean")
                df[gdp_col] = df.groupby(['country', 'year'])[gdp_col].transform(
                    lambda x: x.fillna(x.mean())
                )
        
        # Drop any remaining rows with missing values in key columns
        df = df.dropna(subset=['suicides_no', 'population'] if 'suicides_no' in df.columns else [])
        
        after_missing = df.isnull().sum()
        after_rows = len(df)
        
        self.log_step(
            "Missing Value Treatment",
            before=f"Missing counts:\n{before_missing[before_missing > 0]}\nTotal rows: {before_rows:,}",
            after=f"Missing counts:\n{after_missing[after_missing > 0]}\nTotal rows: {after_rows:,}",
            details=f"Dropped {before_rows - after_rows:,} rows with missing critical fields. "
                   f"Filled HDI with country median, GDP with country-year mean."
        )
        
        print(f"\n Removed {before_rows - after_rows:,} rows")
        print(f" Remaining missing values: {after_missing.sum()}")
        
        return df
    
    def remove_duplicates(self, df: pd.DataFrame) -> pd.DataFrame:
        """Remove duplicate records."""
        print(f"\n{'='*70}")
        print("STEP 2: REMOVING DUPLICATES")
        print(f"{'='*70}")
        
        before_count = len(df)
        duplicates = df.duplicated().sum()
        
        print(f"\nDuplicate rows found: {duplicates:,}")
        
        if duplicates > 0:
            df = df.drop_duplicates()
            after_count = len(df)
            
            self.log_step(
                "Duplicate Removal",
                before=f"Rows: {before_count:,}, Duplicates: {duplicates:,}",
                after=f"Rows: {after_count:,}, Removed: {before_count - after_count:,}"
            )
            
            print(f"Removed {before_count - after_count:,} duplicate rows")
        else:
            print("No duplicates found!")
        
        return df
    
    def standardize_categories(self, df: pd.DataFrame) -> pd.DataFrame:
        """Standardize categorical values."""
        print(f"\n{'='*70}")
        print("STEP 3: STANDARDIZING CATEGORICAL VALUES")
        print(f"{'='*70}")
        
        before_unique = {}
        
        # Standardize sex column
        if 'sex' in df.columns:
            before_unique['sex'] = sorted(df['sex'].unique().tolist())
            print(f"\n🔧 Standardizing 'sex' column")
            print(f"   Before: {before_unique['sex']}")
            
            df['sex'] = df['sex'].str.lower().str.strip()
            df['sex'] = df['sex'].replace({'m': 'male', 'f': 'female'})
            
            print(f"   After: {sorted(df['sex'].unique().tolist())}")
        
        # Standardize age groups
        if 'age' in df.columns:
            before_unique['age'] = sorted(df['age'].unique().tolist())
            print(f"\n🔧 Standardizing 'age' column")
            print(f"   Before: {before_unique['age']}")
            
            df['age'] = df['age'].astype(str).str.strip()
            
            # Fix Excel auto-conversion issues (14-May -> 5-14, etc.)
            excel_date_fixes = {
                '14-May': '5-14',
                'May-14': '5-14',
                '5/14': '5-14',
                '24-15': '15-24',  
                '15-24': '15-24',
                '34-25': '25-34',
                '25-34': '25-34',
                '54-35': '35-54',
                '35-54': '35-54',
                '74-55': '55-74',
                '55-74': '55-74',
                '75+': '75+'
            }
            
            # Standard format mapping
            age_mapping = {
                '5-14 years': '5-14',
                '15-24 years': '15-24',
                '25-34 years': '25-34',
                '35-54 years': '35-54',
                '55-74 years': '55-74',
                '75+ years': '75+'
            }
            
            # Apply Excel fixes first
            df['age'] = df['age'].replace(excel_date_fixes)
            # Then apply standard format mapping
            df['age'] = df['age'].replace(age_mapping)
            
            print(f"   After: {sorted(df['age'].unique().tolist())}")

        
        # Standardize country names
        if 'country' in df.columns:
            print(f"\n🔧 Standardizing country names")
            df['country'] = df['country'].str.strip()
            print(f"   {df['country'].nunique()} unique countries")
        
        self.log_step(
            "Category Standardization",
            before=f"Unique values before: {before_unique}",
            after=f"Sex: {sorted(df['sex'].unique().tolist()) if 'sex' in df.columns else 'N/A'}, "
                  f"Age: {sorted(df['age'].unique().tolist()) if 'age' in df.columns else 'N/A'}",
            details="Standardized sex and age group formats for consistency"
        )
        
        print("Categorical standardization complete")
        
        return df
    
    def remove_redundant_columns(self, df: pd.DataFrame) -> pd.DataFrame:
        """Remove redundant or derivable columns."""
        print(f"\n{'='*70}")
        print("STEP 3.5: REMOVING REDUNDANT COLUMNS")
        print(f"{'='*70}")
        
        before_cols = len(df.columns)
        columns_to_drop = []
        
        # Check for country-year column (redundant since we have country and year separately)
        if 'country-year' in df.columns:
            columns_to_drop.append('country-year')
            print(f"\n🔧 Removing 'country-year' (redundant - we have 'country' and 'year' separately)")
        
        # Check for generation column (often redundant/not useful)
        if 'generation' in df.columns:
            columns_to_drop.append('generation')
            print(f"🔧 Removing 'generation' (derivable from year and age)")
        
        # Remove suicides/100k pop if we're creating suicide_rate
        if 'suicides/100k pop' in df.columns:
            columns_to_drop.append('suicides/100k pop')
            print(f"🔧 Removing 'suicides/100k pop' (will create standardized 'suicide_rate')")
        
        # Drop identified columns
        if columns_to_drop:
            df = df.drop(columns=columns_to_drop, errors='ignore')
            after_cols = len(df.columns)
            
            self.log_step(
                "Redundant Column Removal",
                before=f"Columns: {before_cols}, Identified redundant: {columns_to_drop}",
                after=f"Columns: {after_cols}, Removed: {len(columns_to_drop)}",
                details=f"Dropped redundant columns: {', '.join(columns_to_drop)}"
            )
            
            print(f"\n✓ Removed {len(columns_to_drop)} redundant column(s): {', '.join(columns_to_drop)}")
        else:
            print("\n✓ No redundant columns found")
        
        return df
    
    def fix_data_types(self, df: pd.DataFrame) -> pd.DataFrame:
        """Ensure correct data types."""
        print(f"\n{'='*70}")
        print("STEP 4: FIXING DATA TYPES")
        print(f"{'='*70}")
        
        before_types = df.dtypes.to_dict()
        
        # Convert numeric columns
        print("\n🔧 Converting to numeric types:")
        numeric_candidates = ['year', 'suicides_no', 'population']
        
        # Handle different column name variations
        for col in df.columns:
            if any(x in col.lower() for x in ['gdp', 'hdi', 'suicide', 'population', 'year']):
                if df[col].dtype == 'object':
                    try:
                        df[col] = pd.to_numeric(df[col].str.replace(',', ''), errors='coerce')
                        print(f"   ✓ {col}")
                    except:
                        try:
                            df[col] = pd.to_numeric(df[col], errors='coerce')
                            print(f"   ✓ {col}")
                        except:
                            pass
        
        # Convert year to int
        if 'year' in df.columns:
            df['year'] = df['year'].astype(int)
        
        after_types = df.dtypes.to_dict()
        
        self.log_step(
            "Data Type Correction",
            before=str(before_types),
            after=str(after_types)
        )
        
        print("✓ Data type corrections complete")
        
        return df
    
    def create_derived_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create essential features for analysis."""
        print(f"\n{'='*70}")
        print("STEP 5: CREATING DERIVED FEATURES")
        print(f"{'='*70}")
        
        initial_cols = len(df.columns)
        
        # Suicide rate per 100k (essential metric)
        if 'suicide_rate' not in df.columns and 'suicides/100k pop' not in df.columns:
            df['suicide_rate'] = (df['suicides_no'] / df['population']) * 100000
            print("✓ Created 'suicide_rate' (per 100K population)")
        
        # GDP category (for analysis)
        gdp_col = next((col for col in df.columns if 'gdp' in col.lower()), None)
        if gdp_col:
            try:
                df['gdp_category'] = pd.qcut(df[gdp_col], 
                                             q=4, 
                                             labels=['Low', 'Medium-Low', 'Medium-High', 'High'],
                                             duplicates='drop')
                print("✓ Created 'gdp_category' (quartile-based)")
            except:
                print("⚠ Could not create GDP categories (insufficient variation)")
        
        # HDI category (for analysis)
        hdi_col = next((col for col in df.columns if 'hdi' in col.lower()), None)
        if hdi_col and df[hdi_col].notna().sum() > 0:
            try:
                df['hdi_category'] = pd.cut(df[hdi_col], 
                                           bins=[0, 0.55, 0.7, 0.8, 1.0],
                                           labels=['Low', 'Medium', 'High', 'Very High'])
                print("✓ Created 'hdi_category' (UN classification)")
            except:
                print("⚠ Could not create HDI categories")
        
        final_cols = len(df.columns)
        
        self.log_step(
            "Feature Engineering",
            before=f"Columns: {initial_cols}",
            after=f"Columns: {final_cols} (added {final_cols - initial_cols} features)",
            details="Added: suicide_rate, gdp_category, hdi_category (only essential features)"
        )
        
        print(f"\n✓ Created {final_cols - initial_cols} new feature(s)")
        
        return df
    
    def validate_cleaned_data(self, df: pd.DataFrame) -> Dict:
        """Run validation checks on cleaned data."""
        print(f"\n{'='*70}")
        print("STEP 6: VALIDATING CLEANED DATA")
        print(f"{'='*70}")
        
        validation_results = {
            'total_rows': len(df),
            'total_columns': len(df.columns),
            'missing_values': df.isnull().sum().sum(),
            'duplicates': df.duplicated().sum(),
            'data_types': df.dtypes.to_dict(),
            'year_range': (int(df['year'].min()), int(df['year'].max())) if 'year' in df.columns else None,
            'countries': df['country'].nunique() if 'country' in df.columns else 0,
            'memory_usage': df.memory_usage(deep=True).sum() / 1024**2  # MB
        }
        
        # Check for negative values in numeric columns
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        negative_check = (df[numeric_cols] < 0).sum()
        validation_results['negative_values'] = negative_check[negative_check > 0].to_dict()
        
        print(f"\n✅ Validation Results:")
        print(f"   - Total Rows: {validation_results['total_rows']:,}")
        print(f"   - Total Columns: {validation_results['total_columns']}")
        print(f"   - Missing Values: {validation_results['missing_values']}")
        print(f"   - Duplicates: {validation_results['duplicates']}")
        if validation_results['year_range']:
            print(f"   - Year Range: {validation_results['year_range'][0]} - {validation_results['year_range'][1]}")
        if validation_results['countries'] > 0:
            print(f"   - Countries: {validation_results['countries']}")
        print(f"   - Memory Usage: {validation_results['memory_usage']:.2f} MB")
        
        if validation_results['negative_values']:
            print(f"\n⚠ Warning: Negative values found in: {list(validation_results['negative_values'].keys())}")
        
        self.log_step(
            "Validation",
            before="Running validation checks",
            after=f"All checks completed. {validation_results['total_rows']:,} rows, "
                  f"{validation_results['total_columns']} columns, "
                  f"{validation_results['duplicates']} duplicates"
        )
        
        self.after_stats = validation_results
        
        return validation_results
    
    def log_step(self, step_name: str, before: str, after: str, details: str = ""):
        """Log cleaning step for documentation."""
        self.cleaning_log.append({
            'step': step_name,
            'before': before,
            'after': after,
            'details': details,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
    
    def generate_cleaning_report(self) -> str:
        """Generate markdown report of all cleaning steps."""
        report = "# Data Cleaning Report\n\n"
        report += f"**Generated on:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        report += "---\n\n"
        
        # Summary section
        report += "## Executive Summary\n\n"
        report += f"- **Initial Rows:** {self.before_stats.get('total_rows', 'N/A'):,}\n"
        report += f"- **Final Rows:** {self.after_stats.get('total_rows', 'N/A'):,}\n"
        report += f"- **Initial Columns:** {self.before_stats.get('total_columns', 'N/A')}\n"
        report += f"- **Final Columns:** {self.after_stats.get('total_columns', 'N/A')}\n"
        
        if 'total_rows' in self.before_stats and 'total_rows' in self.after_stats:
            rows_removed = self.before_stats['total_rows'] - self.after_stats['total_rows']
            pct_removed = (rows_removed / self.before_stats['total_rows']) * 100
            report += f"- **Rows Removed:** {rows_removed:,} ({pct_removed:.2f}%)\n"
        
        report += "\n---\n\n"
        
        # Detailed steps
        report += "## Detailed Cleaning Steps\n\n"
        
        for i, log in enumerate(self.cleaning_log, 1):
            report += f"### Step {i}: {log['step']}\n\n"
            report += f"**Timestamp:** {log['timestamp']}\n\n"
            report += f"**Before:**\n```\n{log['before']}\n```\n\n"
            report += f"**After:**\n```\n{log['after']}\n```\n\n"
            if log['details']:
                report += f"**Details:** {log['details']}\n\n"
            report += "---\n\n"
        
        return report
    
    def run_pipeline(self, input_path: str, output_path: str) -> pd.DataFrame:
        """Run complete cleaning pipeline."""
        print(f"\n{'#'*70}")
        print(f"#{'SUICIDE DATASET CLEANING PIPELINE':^68}#")
        print(f"{'#'*70}\n")
        
        # Execute all steps
        df = self.load_data(input_path)
        self.analyze_before_state(df)
        df = self.handle_missing_values(df)
        df = self.remove_duplicates(df)
        df = self.standardize_categories(df)
        df = self.remove_redundant_columns(df)
        df = self.fix_data_types(df)
        df = self.create_derived_features(df)
        
        # Validate
        validation = self.validate_cleaned_data(df)
        
        # Save cleaned data with error handling
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        # Try to save, with fallback if file is locked
        saved = False
        attempts = [
            output_path,
            output_path.replace('.csv', '_new.csv'),
            output_path.replace('.csv', f'_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv')
        ]
        
        for attempt_path in attempts:
            try:
                df.to_csv(attempt_path, index=False)
                output_path = attempt_path  # Update to actual saved path
                saved = True
                print(f"\n{'='*70}")
                print(f"✓ Cleaned data saved to: {output_path}")
                break
            except PermissionError:
                if attempt_path == attempts[-1]:
                    print(f"\n{'='*70}")
                    print(f"❌ ERROR: Cannot save file - it may be open in another program")
                    print(f"   Please close Excel or any other program using the file")
                    print(f"   Attempted paths: {', '.join(attempts)}")
                    raise
                continue
        
        if not saved:
            raise Exception("Could not save cleaned data file")
        
        # Generate and save report
        report = self.generate_cleaning_report()
        report_path = output_path.replace('.csv', '_cleaning_report.md')
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"✓ Cleaning report saved to: {report_path}")
        print(f"{'='*70}\n")
        
        print(f"\n{'#'*70}")
        print(f"#{'CLEANING PIPELINE COMPLETED SUCCESSFULLY':^68}#")
        print(f"{'#'*70}\n")
        
        return df


def main():
    """Main execution function."""
    # Define paths
    input_file = 'data/raw/suicide_dataset.csv'
    output_file = 'data/processed/suicide_cleaned.csv'
    
    # Check if input file exists
    if not os.path.exists(input_file):
        print(f"\n❌ ERROR: Input file not found: {input_file}")
        print(f"Please place your suicide dataset CSV file at: {input_file}")
        return
    
    # Run cleaning pipeline
    cleaner = SuicideDataCleaner()
    cleaned_df = cleaner.run_pipeline(input_file, output_file)
    
    print(f"\n✅ DATASET READY FOR ANALYSIS!")
    print(f"   - Cleaned file: {output_file}")
    print(f"   - Shape: {cleaned_df.shape}")
    print(f"   - Memory: {cleaned_df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")


if __name__ == "__main__":
    main()

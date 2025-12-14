# Data Cleaning Report

**Generated on:** 2025-12-07 23:59:19

---

## Executive Summary

- **Initial Rows:** 28,268
- **Final Rows:** 28,268
- **Initial Columns:** 12
- **Final Columns:** 12
- **Rows Removed:** 0 (0.00%)

---

## Detailed Cleaning Steps

### Step 1: Initial Load

**Timestamp:** 2025-12-07 23:59:19

**Before:**
```
Shape: (28268, 12)
Columns: ['country', 'year', 'sex', 'age', 'suicides_no', 'population', 'suicides/100k pop', 'country-year', 'HDI for year', ' gdp_for_year ($) ', 'gdp_per_capita ($)', 'generation']
```

**After:**
```
Data loaded successfully
```

---

### Step 2: Missing Value Treatment

**Timestamp:** 2025-12-07 23:59:19

**Before:**
```
Missing counts:
HDI for year    19456
dtype: int64
Total rows: 28,268
```

**After:**
```
Missing counts:
HDI for year    1486
dtype: int64
Total rows: 28,268
```

**Details:** Dropped 0 rows with missing critical fields. Filled HDI with country median, GDP with country-year mean.

---

### Step 3: Category Standardization

**Timestamp:** 2025-12-07 23:59:19

**Before:**
```
Unique values before: {'sex': ['female', 'male'], 'age': ['15-24', '15-24 years', '25-34', '25-34 years', '35-44', '35-54 years', '45-54', '5-14 years', '55-64', '55-74 years', '65-74', '75+', '75+ years']}
```

**After:**
```
Sex: ['female', 'male'], Age: ['15-24', '25-34', '35-44', '35-54', '45-54', '5-14', '55-64', '55-74', '65-74', '75+']
```

**Details:** Standardized sex and age group formats for consistency

---

### Step 4: Redundant Column Removal

**Timestamp:** 2025-12-07 23:59:19

**Before:**
```
Columns: 12, Identified redundant: ['country-year', 'generation', 'suicides/100k pop']
```

**After:**
```
Columns: 9, Removed: 3
```

**Details:** Dropped redundant columns: country-year, generation, suicides/100k pop

---

### Step 5: Data Type Correction

**Timestamp:** 2025-12-07 23:59:19

**Before:**
```
{'country': dtype('O'), 'year': dtype('int64'), 'sex': dtype('O'), 'age': dtype('O'), 'suicides_no': dtype('int64'), 'population': dtype('int64'), 'HDI for year': dtype('float64'), ' gdp_for_year ($) ': dtype('O'), 'gdp_per_capita ($)': dtype('int64')}
```

**After:**
```
{'country': dtype('O'), 'year': dtype('int64'), 'sex': dtype('O'), 'age': dtype('O'), 'suicides_no': dtype('int64'), 'population': dtype('int64'), 'HDI for year': dtype('float64'), ' gdp_for_year ($) ': dtype('float64'), 'gdp_per_capita ($)': dtype('int64')}
```

---

### Step 6: Feature Engineering

**Timestamp:** 2025-12-07 23:59:19

**Before:**
```
Columns: 9
```

**After:**
```
Columns: 12 (added 3 features)
```

**Details:** Added: suicide_rate, gdp_category, hdi_category (only essential features)

---

### Step 7: Validation

**Timestamp:** 2025-12-07 23:59:19

**Before:**
```
Running validation checks
```

**After:**
```
All checks completed. 28,268 rows, 12 columns, 0 duplicates
```

---


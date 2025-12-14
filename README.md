# 🌍 Global Suicide Data Analysis Dashboard

## 📋 Project Overview

This project provides a comprehensive, interactive analysis of global suicide trends through data visualization and statistical analysis. Built entirely in Python using Streamlit, it demonstrates professional data science practices including thorough data cleaning, multiple visualization types, and ethical considerations.

### 🎯 Project Objectives

1. **Analyze global suicide patterns** across temporal, geographic, and demographic dimensions
2. **Identify correlations** between economic factors (GDP, HDI) and suicide rates
3. **Create accessible visualizations** that communicate insights clearly
4. **Demonstrate professional data science workflow** from raw data to interactive dashboard
5. **Address ethical considerations** in sensitive data visualization

---

## ✨ Key Features

### 📊 Data Analysis
- ✅ Comprehensive data cleaning pipeline with full documentation
- ✅ Before/after transformation tracking
- ✅ Missing value treatment with multiple strategies
- ✅ Outlier detection and flagging
- ✅ Feature engineering (rates, categories, derived metrics)

### 📈 Visualizations (7+ Types)
1. **Line Charts** - Temporal trends with multiple breakdown options
2. **Bar Charts** - Demographic comparisons (age, gender)
3. **Choropleth Maps** - Geographic distribution (interactive world map)
4. **Scatter Plots** - Economic factor correlations
5. **Heatmaps** - Correlation matrices
6. **Box Plots** - Distribution analysis
7. **Histograms & Violin Plots** - Statistical distributions

### 🎛️ Interactive Dashboard
- Multi-page Streamlit application
- Advanced filtering (year, country, demographics)
- Real-time chart updates
- Data export functionality
- Responsive design

### ♿ Accessibility Features
- Colorblind-friendly palettes throughout
- Clear labels and legends
- Interactive tooltips
- High contrast design
- Readable font sizes

---

## 🏗️ Project Structure

```
DV_Project/
│
├── data/
│   ├── raw/                              # Original dataset (place suicide_dataset.csv here)
│   └── processed/                        # Cleaned data and reports
│       ├── suicide_cleaned.csv           # Cleaned dataset
│       └── suicide_cleaned_cleaning_report.md
│
├── src/
│   ├── data_processing/
│   │   ├── __init__.py
│   │   └── cleaner.py                    # Data cleaning pipeline
│   │
│   ├── visualization/
│   │   ├── __init__.py
│   │   └── charts.py                     # Visualization functions
│   │
│   └── utils/
│       └── __init__.py
│
├── pages/                                # Streamlit pages
│   ├── 1_💰_Economic_Factors.py          # Economic analysis
│   └── 2_📦_Distribution_Analysis.py     # Distribution & outliers
│
├── docs/
│   ├── Analytical_Questions.md           # Research questions addressed
│   ├── Ethical_Considerations.md         # Ethics and accessibility
│   └── Project_Report.md                 # Comprehensive project report
│
├── .streamlit/
│   └── config.toml                       # Streamlit configuration
│
├── Home.py                               # Main dashboard entry point
├── requirements.txt                      # Python dependencies
├── README.md                             # This file
└── task.md                               # Project task tracking

```

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager
- 2GB free disk space

### Step-by-Step Installation

#### 1. Prepare Your Dataset
Place your `suicide_dataset.csv` file in the `data/raw/` directory. The dataset should have these attributes:
- country
- year
- sex
- age
- suicides_no (number of suicides)
- population
- gdp_per_capita (or similar GDP column)
- HDI (Human Development Index) - optional

#### 2. Install Dependencies
```bash
# Navigate to project directory
cd D:\DV_Project

# Install required packages
pip install -r requirements.txt
```

#### 3. Clean the Data
```bash
# Run the data cleaning pipeline
python src/data_processing/cleaner.py
```

This will:
- Clean and validate your data
- Generate `suicide_cleaned.csv`  in `data/processed/`
- Create a detailed cleaning report

#### 4. Launch the Dashboard
```bash
# Start the Streamlit server


```

The dashboard will open in your browser at `http://localhost:8501`

---

## 📊 Dataset Information

### Required Attributes (Minimum 5)
1. **Country** (string) - Geographic location
2. **Year** (integer) - Temporal data (1985-2024)
3. **Sex/Gender** (categorical) - Male/Female
4. **Age** (categorical) - Age groups (05-14, 15-24, 25-34, 35-54, 55-74, 75+)
5. **Suicides_no** (integer) - Number of suicides
6. **Population** (integer) - Population size
7. **GDP per capita** (float) - Economic indicator
8. **HDI** (float, 0-1) - Human Development Index

### Data Sources
Common sources for suicide datasets:
- **WHO**: World Health Organization Global Health Observatory
- **Kaggle**: [Suicide Rates Overview 1985-2016](https://www.kaggle.com/datasets/russellyates88/suicide-rates-overview-1985-to-2016)
- **World Bank**: Development Indicators
- **OECD**: Health Statistics

---

## 🎯 Analytical Questions Addressed

This project answers the following key research questions:

### Temporal Analysis
1. How have global suicide rates changed over time (1985-2016)?
2. What are the long-term trends by decade?
3. Which years show peak and lowest rates?

### Demographic Analysis
4. Which age groups have the highest suicide rates?
5. How do rates differ between males and females?
6. Are there age-gender interaction effects?

### Geographic Analysis
7. Which countries have the highest suicide rates?
8. What are the regional patterns?
9. How does geographic distribution vary over time?

### Economic Factors
10. Is there a correlation between GDP and suicide rates?
11. How does HDI relate to suicide patterns?
12. Do wealthier countries have higher or lower rates?

### Integrated Analysis
13. How do economic factors interact with demographics?
14. What combinations of factors show highest risk?
15. Which patterns are sustained vs. temporal?

See [`docs/Analytical_Questions.md`](docs/Analytical_Questions.md) for detailed answers.

---

## ♿ Accessibility & Ethical Considerations

### Accessibility Features

#### Visual Accessibility
- ✅ **Colorblind-friendly palettes**: Blue/Orange for gender, sequential scales for heat maps
- ✅ **High contrast design**: Clear differentiation between elements
- ✅ **Large, readable fonts**: Minimum 12pt throughout
- ✅ **Clear labels**: All axes, legends, and data points labeled
- ✅ **Alternative text**: Descriptions for all visualizations

#### Interactive Accessibility
- ✅ **Keyboard navigation**: Full keyboard support in Streamlit
- ✅ **Screen reader compatible**: Semantic HTML structure
- ✅ **Responsive design**: Works on various screen sizes
- ✅ **Interactive tooltips**: Hover for additional information

### Ethical Considerations

#### Data Representation
- ✅ **Avoiding misleading scales**: All axes start at appropriate zeros
- ✅ **Honest trend lines**: Using validated statistical methods
- ✅ **Transparent outliers**: Flagged but retained with explanation
- ✅ **Context provided**: All metrics include proper denominators and units

#### Sensitive Content Handling
- ✅ **Content warnings**: Prominent warning on homepage
- ✅ **Respectful language**: Clinical, non-sensational terminology
- ✅ **Resource provision**: Crisis helpline information included
- ✅ **Privacy protection**: No individual-level data displayed

#### Analytical Integrity
- ✅ **Correlation ≠ causation**: Explicitly stated in economic analysis
- ✅ **Limitations acknowledged**: Data gaps and biases documented
- ✅ **Multiple perspectives**: Various demographic and geographic views
- ✅ **Reproducible methods**: Complete code and documentation provided

See [`docs/Ethical_Considerations.md`](docs/Ethical_Considerations.md) for full details.

---

## 📖 Usage Guide

### Navigate the Dashboard

1. **Home Page**: Overview with key metrics and primary visualizations
2. **Economic Factors**: GDP/HDI correlation analysis
3. **Distribution Analysis**: Box plots and outlier detection

### Use Filters

- **Year Range**: Slider to select temporal scope
- **Countries**: Choose all, specific, or top N countries
- **Demographics**: Filter by gender and age groups

### Interact with Charts

- **Hover**: View detailed data points
- **Zoom**: Click and drag to zoom into areas
- **Pan**: Drag to move around zoomed view
- **Download**: Export charts as PNG

### Export Data

- Click "Download Filtered Data" in sidebar
- Get CSV with current filter selections

---

## 🧹 Data Cleaning Process

### Overview
The cleaning pipeline (`src/data_processing/cleaner.py`) performs:

1. **Missing Value Treatment**
   - Critical fields: Drop rows
   - HDI: Fill with country median
   - GDP: Fill with country-year mean

2. **Duplicate Removal**
   - Identifies and removes exact duplicates
   - Logs number removed

3. **Standardization**
   - Sex: Lowercase, consistent labels
   - Age: Standard format (05-14, 15-24, etc.)
   - Country: Trimmed whitespace

4. **Data Type Correction**
   - Numeric conversion for year, counts
   - Proper handling of decimal values

5. **Outlier Detection**
   - IQR method with 3×IQR threshold
   - Flagged but retained

6. **Feature Engineering**
   - Suicide rate per 100K
   - Age ordering for sorting
   - Decade grouping
   - GDP/HDI categories

### Documentation
Every step generates before/after metrics saved in:
`data/processed/suicide_cleaned_cleaning_report.md`

---

## 🛠️ Technologies Used

| Category | Technology | Purpose |
|----------|-----------|---------|
| **Language** | Python 3.8+ | Core programming |
| **Dashboard** | Streamlit 1.28+ | Interactive web app |
| **Data Processing** | Pandas 2.0+ | Data manipulation |
| **Visualization** | Plotly 5.17+ | Interactive charts |
| **Statistical Viz** | Matplotlib, Seaborn | Static visualizations |
| **Analysis** | NumPy, SciPy | Numerical computing |

---

## 📝 Project Requirements Met

✅ **Dataset**: 8 attributes (exceeds minimum 5)
✅ **Structured data**: CSV format
✅ **Clear context**: Global suicide trends analysis
✅ **Analytical objective**: Defined 15 research questions
✅ **Data wrangling**: Comprehensive cleaning with documentation
✅ **Missing values**: Multiple strategies implemented
✅ **Outlier handling**: IQR method with justification
✅ **Standardization**: Categories normalized
✅ **Before/after documentation**: Complete cleaning report
✅ **Multiple visualizations**: 7+ chart types
✅ **Interactive visualization**: All Plotly charts interactive
✅ **Dashboard**: Multi-page Streamlit app
✅ **Ethical considerations**: Documented and implemented
✅ **Accessibility**: Colorblind-friendly, clear labels

---

## 🎓 Academic Use

This project is designed for academic demonstration of:
- Professional data science workflow
- Best practices in data visualization
- Ethical handling of sensitive data
- Interactive dashboard development
- Comprehensive documentation

### Presentation Tips
1. **Start with Home page**: Show overall metrics and filters
2. **Demonstrate interactivity**: Change filters, show real-time updates
3. **Highlight accessibility**: Point out color choices, labels
4. **Show data cleaning**: Display the cleaning report
5. **Discuss ethics**: Reference ethical considerations document
6. **Answer questions**: Use analytical questions as guide

---

## 📚 Documentation Files

- **README.md** (this file): Complete project overview
- **docs/Analytical_Questions.md**: Questions and answers
- **docs/Ethical_Considerations.md**: Ethics and accessibility
- **docs/Project_Report.md**: Comprehensive project report
- **data/processed/..._cleaning_report.md**: Data cleaning log

---

## 🆘 Support & Resources

### If You Need Help
- Check [Streamlit Documentation](https://docs.streamlit.io/)
- Review [Plotly Python Docs](https://plotly.com/python/)
- See data cleaning code comments

### Crisis Resources
If this data affects you personally:
- **US**: National Suicide Prevention Lifeline: 988
- **International**: [findahelpline.com](https://findahelpline.com)

---

## 📧 Contact & Attribution

**Project**: Global Suicide Analysis Dashboard
**Purpose**: Academic Data Visualization Project
**Date**: December 2024

Created as demonstration of professional data science and visualization practices.

---

## 📄 License

This project is created for educational purposes. Please ensure you have proper rights to any datasets used and cite sources appropriately.

---

**Built with 💙 using Python and Streamlit**
**Designed with accessibility and ethics at the forefront**

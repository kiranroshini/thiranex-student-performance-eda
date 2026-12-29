# Student Performance – Exploratory Data Analysis (EDA)

## Project Overview

This project focuses on performing Exploratory Data Analysis (EDA) on a Student Performance dataset using Python.

The objective is to explore student academic records, identify patterns and trends, examine relationships between different variables, and understand factors associated with students' final academic grades.

The project uses statistical analysis and data visualization techniques to present meaningful insights.

## Project Objectives

- Understand and explore student academic data.
- Perform data quality checks and cleaning.
- Calculate statistical summaries.
- Analyze student study habits and academic performance.
- Identify correlations between numerical variables.
- Create meaningful visualizations to communicate findings.

## Dataset Description

**Dataset:** Student Performance – Mathematics (`student-mat.csv`)

- Total Records: 395 students
- Total Columns: 33
- Numerical Columns: 16
- Categorical Columns: 17
- Target of analysis: G3 (Final Grade)

The dataset includes information about student demographics, family background, study time, school activities, previous failures, absences, and academic grades.

The CSV file uses a semicolon (`;`) as its delimiter.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.9.12 | Programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| VS Code | Development environment |

## Project Structure

```text
thiranex-student-performance-eda/
│
├── data/
│   └── student-mat.csv
│
├── outputs/
│   └── charts/
│       ├── correlation_heatmap.png
│       ├── failure_performance.png
│       ├── gender_distribution.png
│       ├── grade_distribution.png
│       └── studytime_performance.png
│
├── data_loading.py
├── data_cleaning.py
├── eda_analysis.py
├── visualizations.py
├── main.py
├── EDA_Report.md
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/kiranroshini/thiranex-student-performance-eda.git
```

### 2. Navigate to the project directory

```bash
cd thiranex-student-performance-eda
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install the required libraries

```bash
pip install -r requirements.txt
```

### 6. Add the dataset

Place `student-mat.csv` inside the `data` folder.

### 7. Run the project

```bash
python main.py
```

## Data Analysis Process

The project follows these stages:

1. **Data Loading:** Load the student dataset using Pandas.
2. **Data Cleaning:** Check for missing values and duplicate records.
3. **Statistical Analysis:** Calculate descriptive statistics and examine academic performance.
4. **Correlation Analysis:** Identify relationships between numerical variables and final grades.
5. **Data Visualization:** Generate charts to understand patterns and trends.
6. **Insight Generation:** Summarize the important findings.

## Key Findings

### 1. Academic Performance

- Average final grade: 10.42
- Highest final grade: 20
- Lowest final grade: 0

### 2. Gender Distribution

- Female students: 208 (52.7%)
- Male students: 187 (47.3%)

### 3. Study Time Analysis

Students in study-time category 3 recorded the highest average final grade of 11.40.

### 4. Previous Failures

Average final grades decreased as the number of previous failures increased:

- Zero failures: 11.25
- One failure: 8.12
- Two failures: 6.24
- Three failures: 5.69

### 5. Correlation Analysis

Important correlations with final grade (G3):

| Variable | Correlation |
|---|---:|
| G2 | 0.905 |
| G1 | 0.801 |
| Failures | -0.360 |
| Medu | 0.217 |
| Fedu | 0.152 |
| Studytime | 0.098 |
| Absences | 0.034 |

Previous-period grades show strong positive correlations with final grades, while previous failures show a negative correlation.

Correlation does not establish causation.

## Data Visualizations

Five visualizations were generated to communicate the analysis results.

### 1. Final Grade Distribution

![Final Grade Distribution](outputs/charts/grade_distribution.png)

### 2. Gender Distribution

![Gender Distribution](outputs/charts/gender_distribution.png)

### 3. Average Grade by Study Time

![Study Time Performance](outputs/charts/studytime_performance.png)

### 4. Average Grade by Previous Failures

![Previous Failures Performance](outputs/charts/failure_performance.png)

### 5. Correlation Heatmap

![Correlation Heatmap](outputs/charts/correlation_heatmap.png)

## Conclusion

This project demonstrates the use of Exploratory Data Analysis to understand student academic performance through statistical summaries, correlation analysis, and visualizations.

The analysis identified meaningful patterns involving previous academic grades, study time, and previous failures.

Through this project, practical experience was gained in Python programming, data cleaning, statistical analysis, and data visualization.

## Author

**Thiranex Internship Project – Task 3**

**Project:** Student Performance – Exploratory Data Analysis
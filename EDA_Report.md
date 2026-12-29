
# Student Performance - Exploratory Data Analysis

## 1. Project Overview

This project performs Exploratory Data Analysis (EDA)
on a student performance dataset to identify patterns
and relationships that may be associated with academic
performance.

The analysis focuses on statistical summaries,
data quality, student demographics, study habits,
previous academic failures and final grades.

## 2. Dataset Description

- Dataset: Student Performance (Mathematics)
- Total Records: 395
- Total Columns: 33
- Numerical Columns: 16
- Categorical Columns: 17
- Target of analysis: G3 (Final Grade)

## 3. Tools and Technologies

- Python 3.9.12
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Visual Studio Code

## 4. Data Cleaning

The dataset was examined for missing values
and duplicate records.

Results:
- Missing Values: 0
- Duplicate Records: 0
- Final Records: 395
- Final Columns: 33

No records required removal or modification.

## 5. Exploratory Data Analysis

### 5.1 Academic Performance

- Average Final Grade: 10.42
- Highest Final Grade: 20
- Lowest Final Grade: 0
- Average Student Age: 16.70

### 5.2 Gender Distribution

- Female Students: 208 (52.7%)
- Male Students: 187 (47.3%)

The dataset contains a slightly higher proportion
of female students.

### 5.3 Study Time Analysis

Average final grades by study-time category:

- Category 1: 10.05
- Category 2: 10.17
- Category 3: 11.40
- Category 4: 11.26

Category 3 recorded the highest average final grade.

### 5.4 Previous Failures Analysis

Average final grades by previous failures:

- 0 failures: 11.25
- 1 failure: 8.12
- 2 failures: 6.24
- 3 failures: 5.69

The results show a decreasing trend in average
final grades as previous failures increase.

### 5.5 Correlation Analysis

Important correlations with final grade (G3):

- G2: 0.905
- G1: 0.801
- Failures: -0.360
- Mother's Education (Medu): 0.217
- Father's Education (Fedu): 0.152
- Study Time: 0.098
- Absences: 0.034

Previous-period grades show strong positive
correlations with final grades.

Previous failures show a moderate negative
correlation with final grades.

## 6. Visualizations

Five visualizations were generated:

1. Final Grade Distribution
2. Gender Distribution
3. Average Grade by Study Time
4. Average Grade by Previous Failures
5. Student Performance Correlation Heatmap

All charts are saved in the outputs/charts folder.

## 7. Key Findings

1. The dataset contains 395 student records
   without missing values or exact duplicates.

2. The average final grade is 10.42.

3. Students in study-time category 3 have the
   highest average final grade.

4. Students with more previous failures tend
   to have lower average final grades.

5. Previous-period grades have strong positive
   correlations with final grades.

## 8. Conclusion

The Exploratory Data Analysis identified several
patterns in student academic performance.

Previous grades and the number of previous failures
show notable relationships with final grades.

Study time also shows some variation in average
academic performance across categories.

The project demonstrates how Python libraries
can be used to clean, analyze and visualize
student data to obtain meaningful insights.

Note: Correlation does not establish causation.
The findings describe relationships within this
dataset and should not be generalized to all students.

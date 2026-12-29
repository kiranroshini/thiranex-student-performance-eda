
# Import pandas library
import pandas as pd

# Import required functions
from data_loading import load_student_data
from data_cleaning import clean_student_data


# Function to perform exploratory data analysis
def perform_eda(data):

    print("\n========== EXPLORATORY DATA ANALYSIS ==========")

    # 1. Statistical summary
    print("\n1. STATISTICAL SUMMARY")
    print(data.describe())

    # 2. Average final grade
    print("\n2. ACADEMIC PERFORMANCE")

    average_grade = data["G3"].mean()
    highest_grade = data["G3"].max()
    lowest_grade = data["G3"].min()

    print("Average Final Grade:", round(average_grade, 2))
    print("Highest Final Grade:", highest_grade)
    print("Lowest Final Grade:", lowest_grade)

    # 3. Gender distribution
    print("\n3. GENDER DISTRIBUTION")
    print(data["sex"].value_counts())

    # 4. Study time analysis
    print("\n4. STUDY TIME ANALYSIS")

    study_performance = data.groupby("studytime")["G3"].mean()

    print("Average Final Grade by Study Time:")
    print(study_performance.round(2))

    # 5. Previous failures analysis
    print("\n5. PREVIOUS FAILURES ANALYSIS")

    failure_performance = data.groupby("failures")["G3"].mean()

    print("Average Final Grade by Previous Failures:")
    print(failure_performance.round(2))

    # 6. Absence analysis
    print("\n6. ABSENCE ANALYSIS")

    absence_performance = data[["absences", "G3"]]

    print(absence_performance.describe())

    # 7. Correlation analysis
    print("\n7. CORRELATION WITH FINAL GRADE")

    correlation = data.corr(numeric_only=True)["G3"]

    correlation = correlation.sort_values(ascending=False)

    print(correlation.round(3))


# Main execution
if __name__ == "__main__":

    student_data = load_student_data()

    cleaned_data = clean_student_data(student_data)

    perform_eda(cleaned_data)

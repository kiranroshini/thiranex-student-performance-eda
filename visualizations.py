
# Import required libraries
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Import project functions
from data_loading import load_student_data
from data_cleaning import clean_student_data


# Create chart folder if it does not exist
os.makedirs("outputs/charts", exist_ok=True)


# Function to create visualizations
def create_visualizations(data):

    print("\n========== CREATING VISUALIZATIONS ==========")

    # Set chart style
    sns.set_style("whitegrid")

    # 1. Final Grade Distribution
    plt.figure(figsize=(8, 5))

    sns.histplot(data["G3"], bins=10, kde=True)

    plt.title("Distribution of Final Student Grades")
    plt.xlabel("Final Grade (G3)")
    plt.ylabel("Number of Students")

    plt.tight_layout()
    plt.savefig("outputs/charts/grade_distribution.png")
    plt.close()

    print("Grade distribution chart saved.")

    # 2. Gender Distribution
    plt.figure(figsize=(7, 5))

    gender_counts = data["sex"].value_counts()

    plt.pie(
        gender_counts,
        labels=["Female", "Male"],
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Student Gender Distribution")

    plt.tight_layout()
    plt.savefig("outputs/charts/gender_distribution.png")
    plt.close()

    print("Gender distribution chart saved.")

    # 3. Average Grade by Study Time
    plt.figure(figsize=(8, 5))

    study_performance = data.groupby("studytime")["G3"].mean()

    sns.barplot(
        x=study_performance.index,
        y=study_performance.values
    )

    plt.title("Average Final Grade by Study Time")
    plt.xlabel("Study Time Category")
    plt.ylabel("Average Final Grade")

    plt.tight_layout()
    plt.savefig("outputs/charts/studytime_performance.png")
    plt.close()

    print("Study time chart saved.")

    # 4. Average Grade by Previous Failures
    plt.figure(figsize=(8, 5))

    failure_performance = data.groupby("failures")["G3"].mean()

    sns.barplot(
        x=failure_performance.index,
        y=failure_performance.values
    )

    plt.title("Average Final Grade by Previous Failures")
    plt.xlabel("Number of Previous Failures")
    plt.ylabel("Average Final Grade")

    plt.tight_layout()
    plt.savefig("outputs/charts/failure_performance.png")
    plt.close()

    print("Previous failures chart saved.")

    # 5. Correlation Heatmap
    plt.figure(figsize=(14, 10))

    correlation = data.corr(numeric_only=True)

    sns.heatmap(
        correlation,
        annot=True,
        cmap="coolwarm",
        fmt=".2f"
    )

    plt.title("Student Performance Correlation Heatmap")

    plt.tight_layout()
    plt.savefig("outputs/charts/correlation_heatmap.png")
    plt.close()

    print("Correlation heatmap saved.")

    print("\nAll visualizations created successfully!")


# Main execution
if __name__ == "__main__":

    student_data = load_student_data()

    cleaned_data = clean_student_data(student_data)

    create_visualizations(cleaned_data)

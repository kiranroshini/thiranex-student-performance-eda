
# Import project functions
from data_loading import load_student_data
from data_cleaning import clean_student_data
from eda_analysis import perform_eda
from visualizations import create_visualizations


# Main function
def main():

    print("=" * 60)
    print("STUDENT PERFORMANCE - EXPLORATORY DATA ANALYSIS")
    print("=" * 60)

    # Step 1: Load dataset
    student_data = load_student_data()

    # Step 2: Clean dataset
    cleaned_data = clean_student_data(student_data)

    # Step 3: Perform exploratory analysis
    perform_eda(cleaned_data)

    # Step 4: Create visualizations
    create_visualizations(cleaned_data)

    print("\n" + "=" * 60)
    print("EDA PROJECT COMPLETED SUCCESSFULLY!")
    print("=" * 60)


# Execute main function
if __name__ == "__main__":
    main()

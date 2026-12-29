
# Import pandas
import pandas as pd

# Import dataset loading function
from data_loading import load_student_data


# Function to clean student data
def clean_student_data(data):

    print("\n========== DATA CLEANING ==========")

    # Create a copy of the original dataset
    cleaned_data = data.copy()

    # Check missing values
    print("\nMissing Values:")
    print(cleaned_data.isnull().sum())

    total_missing = cleaned_data.isnull().sum().sum()

    print("\nTotal Missing Values:", total_missing)

    # Check duplicate records
    duplicate_count = cleaned_data.duplicated().sum()

    print("\nDuplicate Records:", duplicate_count)

    # Remove exact duplicate records if present
    if duplicate_count > 0:
        cleaned_data = cleaned_data.drop_duplicates()
        print("Duplicate records removed.")
    else:
        print("No duplicate records found.")

    # Display final dataset information
    print("\nFinal Dataset Shape:", cleaned_data.shape)

    print("\nData cleaning completed!")

    return cleaned_data


# Main execution
if __name__ == "__main__":

    student_data = load_student_data()

    cleaned_data = clean_student_data(student_data)


# Import pandas library
import pandas as pd

# Function to load the dataset
def load_student_data():

    print("Loading Student Performance Dataset...")

    # Read the CSV file
    data = pd.read_csv("data/student-mat.csv", sep=";")

    print("Dataset loaded successfully!")

    return data


# Function to explore the dataset
def explore_data(data):

    print("\n========== DATASET INFORMATION ==========")

    # Display number of rows and columns
    print("\nDataset Shape:", data.shape)

    # Display first five records
    print("\nFirst Five Records:")
    print(data.head())

    # Display column names
    print("\nColumn Names:")
    print(data.columns.tolist())

    # Display data types and missing values
    print("\nDataset Information:")
    data.info()

    # Display statistical summary
    print("\nStatistical Summary:")
    print(data.describe())


# Main execution
if __name__ == "__main__":

    student_data = load_student_data()

    explore_data(student_data)

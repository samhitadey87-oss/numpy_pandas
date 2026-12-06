import numpy as np
import pandas as pd

def create_1d_array():
    """
    Create a 1D NumPy array with values [1, 2, 3, 4, 5]
    Returns:
        numpy.ndarray: 1D array
    """
    return np.array([1, 2, 3, 4, 5])
arr = np.array([1, 2, 3, 4, 5])
print(arr)

def create_2d_array():
    """
    Create a 2D NumPy array with shape (3,3) of consecutive integers
    Returns:
        numpy.ndarray: 2D array
    """
    arr2 = np.array([[1, 2, 3],
                     [4, 5, 6]])

print("2D Array:")



def array_operations(arr):
    """
    Perform basic array operations:
    1. Calculate mean
    2. Calculate standard deviation
    3. Find max value
    Returns:
        tuple: (mean, std_dev, max_value)
    """
a = np.array([10, 20, 30, 40])
b = np.array([1, 2, 3, 4])

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Square:", a ** 2)

# Create an array
arr = np.array([10, 20, 30, 40, 50])

# 1. Calculate Mean
mean = np.mean(arr)
print("Mean:", mean)

# 2. Calculate Standard Deviation
std_dev = np.std(arr)
print("Standard Deviation:", std_dev)

# 3. Find Maximum Value
maximum = np.max(arr)
print("Maximum Value:", maximum)

def read_csv_file(filepath):
    """
    Read a CSV file using Pandas
    Args:
        filepath (str): Path to CSV file
    Returns:
        pandas.DataFrame: Loaded dataframe
    """
    # Read CSV file
filepath = r"C:\Users\samhi\OneDrive\Desktop\Gen A\Assignment\numpy_pandas\data\sample-data.csv"
df = pd.read_csv(filepath)

# Display dataset
print(df)

# Write data to CSV file
df.to_csv("output.csv", index=False)

print("File saved successfully!")

def handle_missing_values(df):
    """
    Handle missing values in the DataFrame
    1. Identify number of missing values
    2. Fill missing values with appropriate method
    Returns:
        pandas.DataFrame: Cleaned dataframe
    """
data = {
    'Name': ['John', 'Alice', 'Bob', 'David'],
    'Age': [20, np.nan, 21, 23],
    'Marks': [85, 90, np.nan, 95]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Marks'] = df['Marks'].fillna(df['Marks'].mean())

print("\nDataset After Handling Missing Values:")
print(df)

def select_data(df):
    """
    Select specific columns and rows from DataFrame
    Returns:
        pandas.DataFrame: Selected data
    """
    data = {
    'Name': ['John', 'Alice', 'Bob', 'David'],
    'Age': [20, 22, 21, 23],
    'Marks': [85, 90, 78, 95]
}

df = pd.DataFrame(data)

# Select a single column
print("Names:")
print(df['Name'])

# Select multiple columns
print("\nName and Marks:")
print(df[['Name', 'Marks']])

# Select rows using condition
print("\nStudents with Marks greater than 80:")
print(df[df['Marks'] > 80])

# Add a new column
df['Grade'] = ['B', 'A', 'C', 'A']

print("\nUpdated Dataset:")
print(df)

def rename_columns(df):
    """
    Rename columns of the DataFrame
    Returns:
        pandas.DataFrame: DataFrame with renamed columns
    """
    data = {
    'Name': ['John', 'Alice', 'Bob'],
    'Age': [20, 22, 21],
    'Marks': [85, 90, 78]
}

df = pd.DataFrame(data)

print("Original Columns:")
print(df.columns)

# Rename columns
df = df.rename(columns={
    'Name': 'Student_Name',
    'Age': 'Student_Age',
    'Marks': 'Total_Marks'
})

print("\nRenamed Columns:")
print(df)

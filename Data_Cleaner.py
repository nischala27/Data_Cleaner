import pandas as pd
import os

def find_and_read(filename):
    if not os.path.exists(filename):
        print("[Errror] file not found! Please check the path")
        return None
    
    df = pd.read_csv(filename)

    print("Data loaded successfully")
    print(f"Dataset shape : {df.shape[0]} rows and {df.shape[1]} columns")
    print("Here are the first five rows of the messy data ")
    print(df.head())

    print("Information about missing cells")
    print(df.isnull().sum())
    #To drop all null rows or columns.
    df = df.dropna()

    df = df.drop_duplicates()
    print(f"Dataset size after removing all duplicates : {df.shape[0]} rows and {df.shape[1]} columns")
    
    # Normalizing your text data
    df['Product'] = df['Product'].str.lower()
    
    output_file = "cleaned_data.csv"
    df.to_csv(output_file, index=False)

    print(f"Data cleaning is completed look for {output_file} in your documents")

if __name__ == "__main__":
    # Add your file in place of sample_file below
    find_and_read("sample_file.csv")
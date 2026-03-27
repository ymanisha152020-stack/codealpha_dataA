import pandas as pd

def perform_eda():
    try:
        # Task 1 wali file ko load karna
        df = pd.read_csv('data/books_data.csv')
        
        print("\n--- Data Overview ---")
        print(df.head()) # Shuruat ki 5 rows
        
        print("\n--- Statistical Summary ---")
        print(df.describe()) # Mean, Min, Max values
        
        # Trend Analysis: Average price calculate karna
        avg_price = df['Price'].mean()
        print(f"\nAverage Book Price: £{avg_price:.2f}")
        
        # Missing values check karna
        print("\nMissing values in dataset:")
        print(df.isnull().sum())
        
        print("\nTask 2 Complete: Data explored successfully.")
        
    except FileNotFoundError:
        print("Error: 'data/books_data.csv' nahi mili. Pehle Task 1 run karein!")

if __name__ == "__main__":
    perform_eda()
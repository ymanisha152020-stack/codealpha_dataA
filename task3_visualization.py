import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def create_charts():
    try:
        df = pd.read_csv('data/books_data.csv')
        
        # Folder for saving images
        if not os.path.exists('outputs'):
            os.makedirs('outputs')
            
        # Chart 1: Price Distribution (Histogram)
        plt.figure(figsize=(10, 6))
        sns.histplot(df['Price'], bins=10, color='royalblue', kde=True)
        plt.title('Distribution of Book Prices')
        plt.xlabel('Price (£)')
        plt.ylabel('Frequency')
        plt.savefig('outputs/price_distribution.png')
        print("Chart 1 saved: outputs/price_distribution.png")
        
        # Chart 2: Ratings Count (Bar Chart)
        plt.figure(figsize=(10, 6))
        sns.countplot(x='Rating', data=df, palette='viridis', order=['One', 'Two', 'Three', 'Four', 'Five'])
        plt.title('Count of Books per Rating Category')
        plt.savefig('outputs/rating_count.png')
        print("Chart 2 saved: outputs/rating_count.png")
        
        plt.show()
        print("\nTask 3 Complete: All charts generated and saved.")
        
    except FileNotFoundError:
        print("Error: Data file missing. Please run Task 1 first.")

if __name__ == "__main__":
    create_charts()
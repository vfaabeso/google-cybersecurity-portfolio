import pandas as pd

def create_gold_standard(input_file):
    # Read the merged CSV file
    df = pd.read_csv(input_file)
    
    # Remove rows where any column contains a question mark
    clean_df = df[~df.isin(['?']).any(axis=1)]
    
    # Save the clean dataset
    output_file = 'gold_standard.csv'
    clean_df.to_csv(output_file, index=False)
    
    # Print statistics
    total_rows = len(df)
    clean_rows = len(clean_df)
    removed_rows = total_rows - clean_rows
    
    print("\nGold Standard Dataset Creation Summary")
    print("-" * 40)
    print(f"Total entries: {total_rows}")
    print(f"Clean entries: {clean_rows}")
    print(f"Removed entries: {removed_rows}")
    print(f"Retention rate: {(clean_rows/total_rows)*100:.1f}%")
    
    # Show sample of removed entries
    print("\nSample of removed entries:")
    removed_df = df[df.isin(['?']).any(axis=1)]
    print(removed_df[['index', 'word']].head())
    
    print(f"\nGold standard dataset saved to: {output_file}")
    
    return clean_df

if __name__ == "__main__":
    input_file = "merged_majority.csv"
    gold_df = create_gold_standard(input_file)
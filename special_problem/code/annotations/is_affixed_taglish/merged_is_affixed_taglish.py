import pandas as pd
import numpy as np

def load_and_prepare_data():
    # Load the three annotation files without dtype specification first
    ann1 = pd.read_csv("annotation_1.csv")
    ann2 = pd.read_csv("annotation_2.csv")
    ann3 = pd.read_csv("annotation_3.csv")
    
    # Create merged dataframe with index, word and annotations
    merged_df = pd.DataFrame({
        'index': ann1['index'],
        'word': ann1['word'],
        'annotator_1': ann1['is_affixed_taglish'],
        'annotator_2': ann2['is_affixed_taglish'],
        'annotator_3': ann3['is_affixed_taglish']
    })
    
    # Convert index to integer after handling any NA values
    merged_df['index'] = pd.to_numeric(merged_df['index'], errors='coerce').fillna(0).astype('int32')
    
    # Convert annotations to string type and handle special cases
    annotation_cols = ['annotator_1', 'annotator_2', 'annotator_3']
    for col in annotation_cols:
        # First convert float values to integers where possible
        merged_df[col] = merged_df[col].apply(lambda x: str(int(x)) if pd.notnull(x) and str(x).replace('.0', '').isdigit() else '?')
        # Replace any remaining nan or None values with '?'
        merged_df[col] = merged_df[col].fillna('?')
    
    return merged_df

def analyze_annotations(df):
    # Print distribution for each annotator
    print("\nAnnotation Distribution:")
    print("-" * 50)
    
    for col in ['annotator_1', 'annotator_2', 'annotator_3']:
        counts = df[col].value_counts()
        print(f"\n{col}:")
        # Use str() to ensure consistent comparison
        print(f"0 (Not Affixed): {counts.get('0', 0)}")
        print(f"1 (Affixed): {counts.get('1', 0)}")
        print(f"? (Uncertain): {counts.get('?', 0)}")

def create_majority_vote(df):
    # Create a majority vote column
    def get_majority(row):
        # Count occurrences of each value
        values = [str(val) for val in [row['annotator_1'], row['annotator_2'], row['annotator_3']]]
        counts = pd.Series(values).value_counts()
        
        # If any value appears more than once, it's the majority
        if counts.iloc[0] >= 2:
            return counts.index[0]
        # If all different or contains '?', mark as uncertain
        return '?'
    
    df['majority_vote'] = df.apply(get_majority, axis=1)
    return df

def main():
    # Load and prepare data
    merged_df = load_and_prepare_data()
    
    # Analyze annotations
    analyze_annotations(merged_df)
    
    # Add majority vote
    merged_df = create_majority_vote(merged_df)
    
    # Save merged file
    output_file = "merged_is_affixed_taglish.csv"
    merged_df.to_csv(output_file, index=False)
    
    # Print majority vote distribution
    print("\nMajority Vote Distribution:")
    print("-" * 50)
    counts = merged_df['majority_vote'].value_counts()
    print(f"0 (Not Affixed): {counts.get('0', 0)}")
    print(f"1 (Affixed): {counts.get('1', 0)}")
    print(f"? (Uncertain/No Majority): {counts.get('?', 0)}")
    
    print(f"\nMerged file saved as: {output_file}")

if __name__ == "__main__":
    main()
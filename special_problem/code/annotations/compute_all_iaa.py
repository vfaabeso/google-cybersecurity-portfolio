import pandas as pd
import krippendorff
import numpy as np

def encode_annotations(df):
    # Create a mapping of unique values to numbers for each column
    encodings = {}
    numeric_df = df.copy()
    
    for col in ['annotator_1', 'annotator_2', 'annotator_3']:
        # Get unique non-null values
        unique_values = df[col].dropna().unique()
        # Create mapping
        value_map = {val: idx for idx, val in enumerate(unique_values)}
        # Apply mapping
        numeric_df[col] = df[col].map(value_map)
    
    return numeric_df

def compute_alpha(df, column_name):
    # Convert string annotations to numeric values
    numeric_df = encode_annotations(df)
    
    # Create matrix of annotations
    data_matrix = numeric_df[['annotator_1', 'annotator_2', 'annotator_3']].T.to_numpy()
    
    # Compute alpha
    alpha = krippendorff.alpha(reliability_data=data_matrix, level_of_measurement='nominal')
    return alpha

def load_and_analyze_column(filename, column_name):
    # Read the merged file
    df = pd.read_csv(filename)
    
    # Replace empty strings and '?' with nan
    df = df.replace(['?', ''], np.nan)
    
    # Compute and return alpha
    alpha = compute_alpha(df, column_name)
    return alpha

def main():
    # Define files and their columns
    annotations = {
        'spelling_correction/merged_spelling_correction.csv': 'spelling_correction',
        'hyphenation_capitalization/merged_hyphenation_capitalization.csv': 'hyphenation_capitalization',
        'stem_lemma/merged_stem.csv': 'stem',
        'stem_lemma/merged_lemma.csv': 'lemma'
    }
    
    print("\nKrippendorff's Alpha Results")
    print("-" * 40)
    
    # Compute alpha for each annotation type
    for filepath, column in annotations.items():
        try:
            alpha = load_and_analyze_column(filepath, column)
            print(f"{column}: {alpha:.3f}")
        except Exception as e:
            print(f"Error processing {column}: {str(e)}")

if __name__ == "__main__":
    main()
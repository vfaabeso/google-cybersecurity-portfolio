import pandas as pd

def load_annotations():
    # Load the three annotation files
    ann1 = pd.read_csv("annotation_1.csv")
    ann2 = pd.read_csv("annotation_2.csv")
    ann3 = pd.read_csv("annotation_3.csv")
    
    # Load the majority vote file
    majority = pd.read_csv("merged_is_affixed_taglish.csv")
    
    return ann1, ann2, ann3, majority

def create_merged_file(ann1, ann2, ann3, majority, column_name):
    # Filter majority vote file for rows where is_affixed_taglish is 1
    selected_indices = majority[majority['majority_vote'] == '1']['index']
    
    # Create merged dataframe with only the selected indices
    merged_df = pd.DataFrame({
        'index': selected_indices,
        'word': majority[majority['majority_vote'] == '1']['word'],
        f'annotator_1': ann1[ann1['index'].isin(selected_indices)][column_name],
        f'annotator_2': ann2[ann2['index'].isin(selected_indices)][column_name],
        f'annotator_3': ann3[ann3['index'].isin(selected_indices)][column_name]
    })
    
    # Save to CSV
    output_file = f"merged_{column_name}.csv"
    merged_df.to_csv(output_file, index=False)
    print(f"Created {output_file}")
    
    return merged_df

def main():
    # Load all files
    ann1, ann2, ann3, majority = load_annotations()
    
    # Columns to process
    columns = ['spelling_correction', 'hyphenation_capitalization', 'stem', 'lemma']
    
    # Create merged files for each column
    merged_files = {}
    for column in columns:
        merged_files[column] = create_merged_file(ann1, ann2, ann3, majority, column)
        
    # Print summary
    print("\nSummary of merged files:")
    print("-" * 40)
    for column in columns:
        num_rows = len(merged_files[column])
        print(f"{column}: {num_rows} rows")

if __name__ == "__main__":
    main()
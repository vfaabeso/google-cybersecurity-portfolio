import pandas as pd

def load_majority_files():

    files = {
        'spelling': pd.read_csv('majority_spelling_correction.csv'),
        'hyphenation': pd.read_csv('majority_hyphenation_capitalization.csv'),
        'stem': pd.read_csv('majority_stem.csv'),
        'lemma': pd.read_csv('majority_lemma.csv')
    }
    return files

def merge_majority_decisions(files):

    # Start with first file
    merged_df = files['spelling'][['index', 'word', 'majority']].rename(
        columns={'majority': 'majority_spelling'})
    
    # Merge with hyphenation
    merged_df = pd.merge(
        merged_df,
        files['hyphenation'][['index', 'word', 'majority']].rename(
            columns={'majority': 'majority_hyphenation'}),
        on=['index', 'word'],
        how='outer'
    )
    
    # Merge with stem
    merged_df = pd.merge(
        merged_df,
        files['stem'][['index', 'word', 'majority']].rename(
            columns={'majority': 'majority_stem'}),
        on=['index', 'word'],
        how='outer'
    )
    
    # Merge with lemma
    merged_df = pd.merge(
        merged_df,
        files['lemma'][['index', 'word', 'majority']].rename(
            columns={'majority': 'majority_lemma'}),
        on=['index', 'word'],
        how='outer'
    )
    
    # Sort by index
    merged_df = merged_df.sort_values('index')
    
    return merged_df

def main():
    # Load all files
    files = load_majority_files()
    
    # Merge files
    final_df = merge_majority_decisions(files)
    
    # Save merged file
    output_file = 'consolidated_annotations.csv'
    final_df.to_csv(output_file, index=False)
    
    # Print summary
    print("\nMerged File Summary:")
    print("-" * 50)
    print(f"Total entries: {len(final_df)}")
    print("\nColumns:")
    for col in final_df.columns:
        missing = final_df[col].isna().sum()
        print(f"{col}: {missing} missing values")
    
    print(f"\nSaved to: {output_file}")

if __name__ == "__main__":
    main()
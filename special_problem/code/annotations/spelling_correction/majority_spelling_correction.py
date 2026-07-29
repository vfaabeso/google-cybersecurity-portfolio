import pandas as pd

def get_majority_spelling(row):

    # Get all non-empty annotations
    spellings = [row['annotator_1'], row['annotator_2'], row['annotator_3']]
    spellings = [s for s in spellings if pd.notna(s) and s != '']
    
    if not spellings:  # If all empty
        return '?'
    
    # Count occurrences of each spelling
    spelling_counts = pd.Series(spellings).value_counts()
    
    # If any spelling appears more than once, it's the majority
    if spelling_counts.iloc[0] >= 2:
        return spelling_counts.index[0]
    
    # If all different or no clear majority
    return '?'

def analyze_spelling_agreement():
    # Read the merged spelling corrections file
    df = pd.read_csv('merged_spelling_correction.csv')
    
    # Add majority vote column
    df['majority_spelling'] = df.apply(get_majority_spelling, axis=1)
    
    # Calculate statistics
    total_words = len(df)
    agreement_counts = {
        'full_agreement': sum(df.apply(lambda x: len(set([x['annotator_1'], x['annotator_2'], x['annotator_3']]) - {''}) == 1, axis=1)),
        'majority_agreement': sum(df['majority_spelling'] != '?'),
        'no_agreement': sum(df['majority_spelling'] == '?')
    }
    
    # Print analysis
    print("\nSpelling Correction Agreement Analysis")
    print("-" * 40)
    print(f"Total words analyzed: {total_words}")
    print(f"Full agreement (all 3 annotators): {agreement_counts['full_agreement']} ({agreement_counts['full_agreement']/total_words*100:.1f}%)")
    print(f"Majority agreement (2+ annotators): {agreement_counts['majority_agreement']} ({agreement_counts['majority_agreement']/total_words*100:.1f}%)")
    print(f"No agreement: {agreement_counts['no_agreement']} ({agreement_counts['no_agreement']/total_words*100:.1f}%)")
    
    # Save results
    output_file = "majority_spelling_correction.csv"
    df.to_csv(output_file, index=False)
    print(f"\nResults saved to: {output_file}")
    
    return df

if __name__ == "__main__":
    df_with_majority = analyze_spelling_agreement()
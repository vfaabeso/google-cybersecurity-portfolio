import pandas as pd

def get_majority_hyphenation(row):
    # Get all non-empty annotations (exclude empty strings and NaN)
    patterns = [row['annotator_1'], row['annotator_2'], row['annotator_3']]
    patterns = [p for p in patterns if pd.notna(p) and p != '']
    
    if not patterns:  # If all empty
        return '?'
    
    # Count occurrences of each pattern
    pattern_counts = pd.Series(patterns).value_counts()
    
    # If any pattern appears more than once, it's the majority
    if pattern_counts.iloc[0] >= 2:
        return pattern_counts.index[0]
    
    # If all different or no clear majority
    return '?'

def analyze_hyphenation_agreement():
    # Read the merged hyphenation/capitalization file
    df = pd.read_csv('merged_hyphenation_capitalization.csv')
    
    # Add majority vote column
    df['majority_pattern'] = df.apply(get_majority_hyphenation, axis=1)
    
    # Calculate statistics
    total_words = len(df)
    agreement_counts = {
        'full_agreement': sum(df.apply(lambda x: len(set([
            x['annotator_1'], x['annotator_2'], x['annotator_3']
        ]) - {''}) == 1 and pd.notna(x['annotator_1']), axis=1)),
        'majority_agreement': sum(df['majority_pattern'] != '?'),
        'no_agreement': sum(df['majority_pattern'] == '?')
    }
    
    # Print analysis
    print("\nHyphenation/Capitalization Agreement Analysis")
    print("-" * 50)
    print(f"Total words analyzed: {total_words}")
    print(f"Full agreement (all 3 annotators): {agreement_counts['full_agreement']} ({agreement_counts['full_agreement']/total_words*100:.1f}%)")
    print(f"Majority agreement (2+ annotators): {agreement_counts['majority_agreement']} ({agreement_counts['majority_agreement']/total_words*100:.1f}%)")
    print(f"No agreement: {agreement_counts['no_agreement']} ({agreement_counts['no_agreement']/total_words*100:.1f}%)")
    
    # Save results
    output_file = "majority_hyphenation_capitalization.csv"
    df.to_csv(output_file, index=False)
    print(f"\nResults saved to: {output_file}")
    
    return df

if __name__ == "__main__":
    df_with_majority = analyze_hyphenation_agreement()
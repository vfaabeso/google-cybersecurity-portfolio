import pandas as pd

def get_majority_annotation(row):

    # Get all non-empty annotations
    annotations = [str(row['annotator_1']), str(row['annotator_2']), str(row['annotator_3'])]
    annotations = [a for a in annotations if pd.notna(a) and a != '' and a != 'nan']
    
    if not annotations: 
        return '?'
    
    # Count occurrences of each annotation
    annotation_counts = pd.Series(annotations).value_counts()
    
    # If any annotation appears more than once, it's the majority
    if annotation_counts.iloc[0] >= 2:
        return annotation_counts.index[0]
    
    # If all different or no clear majority
    return '?'

def analyze_agreement(file_path, annotation_type):

    df = pd.read_csv(file_path)
    
    # Add majority vote column
    df['majority_vote'] = df.apply(get_majority_annotation, axis=1)
    
    # Calculate statistics
    total_words = len(df)
    agreement_counts = {
        'full_agreement': sum(df.apply(lambda x: len(set([
            str(x['annotator_1']), str(x['annotator_2']), str(x['annotator_3'])
        ]) - {'', 'nan'}) == 1 and pd.notna(x['annotator_1']), axis=1)),
        'majority_agreement': sum(df['majority_vote'] != '?'),
        'no_agreement': sum(df['majority_vote'] == '?')
    }
    
    # Print analysis
    print(f"\n{annotation_type} Agreement Analysis")
    print("-" * 50)
    print(f"Total words analyzed: {total_words}")
    print(f"Full agreement (all 3 annotators): {agreement_counts['full_agreement']} ({agreement_counts['full_agreement']/total_words*100:.1f}%)")
    print(f"Majority agreement (2+ annotators): {agreement_counts['majority_agreement']} ({agreement_counts['majority_agreement']/total_words*100:.1f}%)")
    print(f"No agreement: {agreement_counts['no_agreement']} ({agreement_counts['no_agreement']/total_words*100:.1f}%)")
    
    # Save results
    output_file = f"{annotation_type.lower()}_with_majority.csv"
    df.to_csv(output_file, index=False)
    print(f"Results saved to: {output_file}")
    
    return df

def main():
    # Process both stem and lemma files
    stem_df = analyze_agreement('merged_stem.csv', 'Stem')
    lemma_df = analyze_agreement('merged_lemma.csv', 'Lemma')

if __name__ == "__main__":
    main()
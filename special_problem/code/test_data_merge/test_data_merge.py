import pandas as pd

# Read the CSV files
annotated_df = pd.read_csv("annotated_words.csv")
sampled_df = pd.read_csv("sampled_words.csv")

# Select only the required columns
annotated_df = annotated_df[['spelling_correction', 'stem']]
annotated_df = annotated_df.rename(columns={'spelling_correction': 'word'})
sampled_df = sampled_df[['word', 'stem']]

# Concatenate (append) the dataframes
merged_df = pd.concat([sampled_df, annotated_df], ignore_index=True)

# Shuffle the rows
shuffled_df = merged_df.sample(frac=1).reset_index(drop=True)

# Save the shuffled data
shuffled_df.to_csv("merged_shuffled_data.csv", index=False)

# Print some statistics
print("\nMerged Data Statistics:")
print("-" * 40)
print(f"Total rows: {len(shuffled_df)}")
print(f"Unique words: {shuffled_df['word'].nunique()}")
print("\nFirst few rows of shuffled data:")
print(shuffled_df.head())
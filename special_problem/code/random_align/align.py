import pandas as pd

# load the two files
df_main = pd.read_csv("annotation_task_template.csv")
df_sub = pd.read_csv("merged_output.csv")

# Convert is_affixed_taglish to integer type in both dataframes
if 'is_affixed_taglish' in df_main.columns:
    df_main['is_affixed_taglish'] = df_main['is_affixed_taglish'].astype('Int64')
if 'is_affixed_taglish' in df_sub.columns:
    df_sub['is_affixed_taglish'] = df_sub['is_affixed_taglish'].astype('Int64')

# merge on index and word columns with left join
df_merged = pd.merge(df_main, df_sub, on=['index', 'word'], how='left', suffixes=('', '_y'))

# create a copy to avoid chained assignment warning
df_result = df_merged.copy()

# for each column that exists in both dataframes
for col in df_main.columns:
    if col in df_sub.columns and col not in ['index', 'word']:
        # Update values using loc to avoid warning
        mask = df_result[col].isna()
        df_result.loc[mask, col] = df_result.loc[mask, f"{col}_y"]
        # drop the _y column
        df_result = df_result.drop(f"{col}_y", axis=1, errors='ignore')

# save the merged dataframe
df_result.to_csv("aligned_annotations.csv", index=False)
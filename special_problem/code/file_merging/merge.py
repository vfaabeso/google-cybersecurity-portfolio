import pandas as pd

# load the two files

# index, word, is_affixed_taglish
df_main = pd.read_csv("resulting_wordlist_2025_05_12.csv")
# index, word, spelling_correction, hyphenation_capitalization, stem, lemma  
df_sub = pd.read_csv("taglish_words_with_corrections_2025_05_12.csv")

#left join the two dfs with word as the key
df_merged = pd.merge(df_main, df_sub.drop(columns=['index']), on='word', how='left')

# save it finally
df_merged.to_csv("merged_output.csv", index=False)
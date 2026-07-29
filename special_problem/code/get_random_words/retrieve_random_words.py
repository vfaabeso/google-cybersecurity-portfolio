# import nltk
# nltk.download('words')

import random
from nltk.corpus import words
import pandas as pd

word_list = words.words()

sample_size = 302  # same number of words as the dataset
sampled_words = random.sample(word_list, sample_size)

sampled_df = pd.DataFrame({'word': sampled_words})
sampled_df['word'] = sampled_df['word'].str.lower()
sampled_df['stem'] = sampled_df['word']

sampled_df.to_csv("sampled_words.csv", index=False)

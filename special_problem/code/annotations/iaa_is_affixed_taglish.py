import pandas as pd
import krippendorff
import numpy as np

# load each file
ann1 = pd.read_csv("annotation_1.csv")
ann2 = pd.read_csv("annotation_2.csv")
ann3 = pd.read_csv("annotation_3.csv")

df = pd.DataFrame({
    'index': ann1['index'],
    'ann1': ann1['is_affixed_taglish'],
    'ann2': ann2['is_affixed_taglish'],
    'ann3': ann3['is_affixed_taglish']
})

# let '?' be nan values
df = df.replace('?', np.nan)

# convert to numeric matrix
data_matrix = df[['ann1', 'ann2', 'ann3']].astype(float).T.to_numpy()

# compute alpha (nominal metric for categorical variables like this)
alpha = krippendorff.alpha(reliability_data=data_matrix, level_of_measurement='nominal')

print(f"Krippendorff's alpha: {alpha}")
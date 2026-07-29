# DESIGN AND IMPLEMENTATION OF A RULE-BASED STEMMING ALGORITHM FOR ENGLISH WORDS WITH TAGALOG MORPHOLOGY
Authors: Victor Farrel Angelo A. Beso and Rachel Edita O. Roxas Ph.D.

The integration of loanwords from English into Tagalog presents unique
challenges in natural language processing, particularly in morphological analysis and
stemming tasks. This study introduces a rule-based stemmer for English words with
Tagalog morphology, informed by the morphological structure tabulation of Sulit et al.
(2024). The stemmer leverages insights into common affixation, partial duplication, and
compounding structures of English loanwords in Tagalog, enabling robust segmentation
into stems. The stemmer was evaluated on an annotated dataset, with accuracy of
91.1960%. This work contributes to low-resource NLP by providing a reusable
rule-based framework, a linguistically-informed dataset, and insights into the
computational modeling of code-mixed languages. The stemmer lays foundational
groundwork for further research in Taglish and other code-mixed language processing
tasks.

Keywords: Taglish, Text Stemming, Code-Mixing, LowResource Languages

---

# FILE PATH DETAILS
1. code - where most of the code resides, including the main program
2. consent_forms - consent form of the other two annotators
3. other_files - annotation guidelines included
4. presentation - presentation files

## `code` folder
0. program - the main program to be run
1. annotations - annotations per row, computing the Krippendorff's alpha, getting the majority voting-based dataset
2. file_merging - merging `resulting_wordlist` and `taglish_words_with_corrections`
3. get_random_words - selecting random words from NLTK's "words" English wordlist
4. images - images for the README.md
5. other_notebooks - filtration of the OSCAR corpus words into the remaining 26000 candidate Taglish words
6. random_align - aligning randomized selected words with my self-annotations
7. test_data_merge - merging of the annotated and sampled words
8. wordlist_extraction - wordlists in English and Tagalog, with the SCOWL wordlist library used
9. select_random.py - randomly selects 10% of the words from `resulting_wordlist.csv`

The remaining CSV files are self-annotated data.

import csv
import random

#input and output file paths
input_file = "resulting_wordlist.csv" 
output_file = "random_10_percent_wordlist.csv"

def process_wordlist(input_file, output_file):

    with open(input_file, mode='r', newline='', encoding='utf-8') as infile:
        reader = csv.reader(infile)
        words = list(reader)

    #add indexes per word
    indexed_words = [{"index": i, "word": row[0], "is_affixed_taglish": ""} for i, row in enumerate(words)]

    #sample size is 10% of the total number of words
    sample_size = len(indexed_words) // 10
    random_sample = random.sample(indexed_words, sample_size)

    #write output to csv
    with open(output_file, mode='w', newline='', encoding='utf-8') as outfile:
        fieldnames = ["index", "word", "is_affixed_taglish"]
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(random_sample)

process_wordlist(input_file, output_file)

print(f"Random 10% of the words have been saved to '{output_file}'.")
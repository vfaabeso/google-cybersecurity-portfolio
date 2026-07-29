import re

input_file = 'wl.txt'
output_file = 'modified_wl.txt'

unique_words = set()

with open(input_file, 'r') as file:
    for line in file:
        word = line.strip().lower()
        cleaned_word = re.sub(r'[^a-z]', '', word)
        if len(cleaned_word) > 2:
            unique_words.add(cleaned_word)

with open(output_file, 'w') as file:
    for word in sorted(unique_words):
        file.write(word + '\n')

print(f"Modified word list created: {output_file}")
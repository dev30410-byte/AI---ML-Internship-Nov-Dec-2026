"""
Task 9. Word counter
Count how many times each word appears in "the cat and the dog and the bird" using a dictionary. Print the words from the most frequent to the least frequent.
Bonus: make it work for "The cat, and the Dog. And THE bird!" (turn it to lower case and remove the punctuation first).
Hint: freq[word] = freq.get(word, 0) + 1 and sorted(freq.items(), key=lambda item: item[1], reverse=True)
"""

from string import punctuation

def word_counter(text):

    text = text.lower()

    text = text.translate(str.maketrans("", "", punctuation))

    words = text.split()

    freq = {}

    for word in words:
        freq[word] = freq.get(word, 0) + 1

    sorted_words = sorted(
        freq.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return sorted_words


text1 = "the cat and the dog and the bird"

print("----- ORIGINAL SENTENCE -----")

result1 = word_counter(text1)

for word, count in result1:
    print(f"{word}: {count}")



# Sentence with Punctuation

text2 = "The cat, and the Dog. And THE bird!"

print("\n----- BONUS SENTENCE -----")

result2 = word_counter(text2)

for word, count in result2:
    print(f"{word}: {count}")
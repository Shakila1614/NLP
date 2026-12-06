
import nltk
from nltk.tokenize import word_tokenize
from nltk.util import ngrams
from nltk.stem import PorterStemmer
from collections import Counter

# Input sentence
text = "I love natural language processing"

# Step 1: Tokenization
tokens = word_tokenize(text.lower())

print("Original Text:")
print(text)

# Step 2: Morphological Analysis
print("\n--- Morphological Analysis ---")

ps = PorterStemmer()

for word in tokens:
    if word.isalpha():
        print(word, "->", ps.stem(word))

# Step 3: N-Gram Generation

print("\n--- Unigram ---")
unigrams = list(ngrams(tokens, 1))
print(unigrams)

print("\n--- Bigram ---")
bigrams = list(ngrams(tokens, 2))
print(bigrams)

print("\n--- Trigram ---")
trigrams = list(ngrams(tokens, 3))
print(trigrams)

# Step 4: N-Gram Smoothing
print("\n--- Laplace Smoothing ---")

bigram_counts = Counter(bigrams)
unigram_counts = Counter(tokens)

vocab_size = len(set(tokens))

# Calculate smoothed probability
word1 = "love"
word2 = "python"

count_bigram = bigram_counts[(word1, word2)]
count_word1 = unigram_counts[word1]

probability = (count_bigram + 1) / (count_word1 + vocab_size)

print("Bigram:", word1, word2)
print("Bigram Count:", count_bigram)
print("Word Count:", count_word1)
print("Vocabulary Size:", vocab_size)
print("Smoothed Probability:", probability)

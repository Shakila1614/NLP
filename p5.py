
import nltk

from nltk.tokenize import word_tokenize
from nltk import pos_tag

# Download required resources
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger')
nltk.download('averaged_perceptron_tagger_eng')

# Input sentence
text = "The beautiful girl sings a song."

# Step 1: Tokenization
tokens = word_tokenize(text)

print("Original Sentence:")
print(text)

print("\nTokens:")
print(tokens)

# Step 2: POS Tagging
pos_tags = pos_tag(tokens)

print("\nPOS Tagging Result:")

for word, tag in pos_tags:
    print(word, ":", tag)

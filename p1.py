
import nltk
import string

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# Download required NLTK resources
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

# Input text
text = "I am learning Natural Language Processing. It is very interesting."

# Step 1: Tokenization
tokens = word_tokenize(text)

print("Original Text:")
print(text)

print("\nTokens:")
print(tokens)

# Step 2: Stop Word Removal
stop_words = set(stopwords.words('english'))

filtered_words = [
    word for word in tokens
    if word.lower() not in stop_words
    and word not in string.punctuation
]

print("\nAfter Stop Word Removal:")
print(filtered_words)

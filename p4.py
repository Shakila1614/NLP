
from nltk.stem import PorterStemmer

# Create Porter Stemmer object
ps = PorterStemmer()

# Input words
words = [
    "playing",
    "played",
    "plays",
    "studies",
    "studying",
    "connected",
    "connection",
    "running"
]

# Apply Stemming
print("Original Word\tStemmed Word")
print("--------------------------------")

for word in words:
    stem = ps.stem(word)
    print(word, "\t\t", stem)

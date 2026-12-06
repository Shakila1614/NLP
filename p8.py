
import nltk
from nltk.corpus import cmudict

# Download CMU Pronouncing Dictionary
nltk.download('cmudict')

# Load pronunciation dictionary
pronouncing_dict = cmudict.dict()

# Function for Grapheme-to-Phoneme conversion
def g2p_conversion(word):

    word = word.lower()

    if word in pronouncing_dict:
        pronunciation = pronouncing_dict[word][0]
        return pronunciation

    else:
        return "Pronunciation not found"


# Input words
words = ["cat", "dog", "book", "sun", "hello"]

print("Grapheme-to-Phoneme Conversion\n")

for word in words:
    phonemes = g2p_conversion(word)

    print("Word:", word)
    print("Phonemes:", phonemes)
    print()

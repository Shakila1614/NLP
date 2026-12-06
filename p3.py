
import nltk

# Download required resources
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('wordnet')
nltk.download('omw-1.4')

from nltk.tokenize import word_tokenize
from nltk.wsd import lesk

# Input sentences
sentences = [
    "I deposited money in the bank",
    "He sat on the bank of the river"
]

target_word = "bank"

# Word Sense Disambiguation
for sentence in sentences:

    tokens = word_tokenize(sentence)

    result = lesk(tokens, target_word)

    print("\nSentence:", sentence)

    if result:
        print("Target Word:", target_word)
        print("Meaning:", result.definition())
        print("Synset:", result.name())
    else:
        print("Meaning not found")

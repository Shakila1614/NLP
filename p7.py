
import nltk
import math
from collections import Counter, defaultdict
from nltk.tokenize import word_tokenize

# Download tokenizer resources
nltk.download('punkt')
nltk.download('punkt_tab')

# Training dataset: (word, POS tag)
training_data = [
    [('I', 'PRP'), ('book', 'VB'), ('a', 'DT'), ('ticket', 'NN')],
    [('They', 'PRP'), ('book', 'VBP'), ('tickets', 'NNS')],
    [('The', 'DT'), ('book', 'NN'), ('is', 'VBZ'),
     ('interesting', 'JJ')],
    [('She', 'PRP'), ('reads', 'VBZ'), ('a', 'DT'),
     ('book', 'NN')],
    [('He', 'PRP'), ('likes', 'VBZ'), ('the', 'DT'),
     ('book', 'NN')]
]

# Count transition and emission frequencies
transition_counts = defaultdict(Counter)
emission_counts = defaultdict(Counter)
tag_counts = Counter()
vocabulary = set()
tags = set()

for sentence in training_data:
    previous_tag = 'START'

    for word, tag in sentence:
        word = word.lower()

        transition_counts[previous_tag][tag] += 1
        emission_counts[tag][word] += 1

        tag_counts[tag] += 1
        vocabulary.add(word)
        tags.add(tag)

        previous_tag = tag

# Add-one smoothing
num_tags = len(tags)
vocab_size = len(vocabulary) + 1

def transition_probability(previous_tag, current_tag):
    count = transition_counts[previous_tag][current_tag]
    total = sum(transition_counts[previous_tag].values())

    return (count + 1) / (total + num_tags)

def emission_probability(word, tag):
    count = emission_counts[tag][word.lower()]
    total = tag_counts[tag]

    return (count + 1) / (total + vocab_size)


# Viterbi Algorithm
def viterbi(words):
    words = [word.lower() for word in words]

    viterbi_table = [{}]
    backpointer = [{}]

    # Initialization
    for tag in tags:
        prob = (
            transition_probability('START', tag)
            * emission_probability(words[0], tag)
        )

        viterbi_table[0][tag] = math.log(prob)
        backpointer[0][tag] = None

    # Recursion
    for i in range(1, len(words)):
        viterbi_table.append({})
        backpointer.append({})

        for current_tag in tags:
            candidates = []

            for previous_tag in tags:
                score = (
                    viterbi_table[i - 1][previous_tag]
                    + math.log(transition_probability(
                        previous_tag, current_tag))
                    + math.log(emission_probability(
                        words[i], current_tag))
                )

                candidates.append((score, previous_tag))

            best_score, best_previous = max(candidates)

            viterbi_table[i][current_tag] = best_score
            backpointer[i][current_tag] = best_previous

    # Termination
    best_last_tag = max(
        viterbi_table[-1],
        key=viterbi_table[-1].get
    )

    best_tags = [best_last_tag]

    # Backtracking
    for i in range(len(words) - 1, 0, -1):
        best_last_tag = backpointer[i][best_last_tag]
        best_tags.append(best_last_tag)

    best_tags.reverse()

    return list(zip(words, best_tags))


# Test sentence
sentence = "They book a ticket"
tokens = word_tokenize(sentence)

print("Input Sentence:", sentence)
print("\nPOS Tags:")

result = viterbi(tokens)

for word, tag in result:
    print(word, "->", tag)


# Word Analysis and Word Generation in NLP

# Step 1: Input a word
word = input("Enter a word: ")

# Step 2: Word Analysis
print("\n--- Word Analysis ---")

print("Original Word:", word)
print("Word Length:", len(word))

# Count vowels and consonants
vowels = "aeiouAEIOU"

vowel_count = 0
consonant_count = 0

for ch in word:
    if ch.isalpha():
        if ch in vowels:
            vowel_count += 1
        else:
            consonant_count += 1

print("Vowel Count:", vowel_count)
print("Consonant Count:", consonant_count)

# Prefix and Suffix
print("First 3 Letters (Prefix):", word[:3])
print("Last 3 Letters (Suffix):", word[-3:])

# Step 3: Word Generation
print("\n--- Word Generation ---")

base_word = word

print("Base Word:", base_word)
print("Generated Words:")

print(base_word + "s")
print(base_word + "ed")
print(base_word + "ing")
print(base_word + "er")

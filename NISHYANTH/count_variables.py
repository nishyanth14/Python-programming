sentence = "the quick brown fox jumps over the lazy dog"
vowel_count = 0
for letter in sentence:
    if letter in "aeiou":
        vowel_count += 1

print("vowel_count: ", vowel_count)
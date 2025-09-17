words = ["apple","bannana","carrot","drumstick","egg","fish"]

vowels = [ w for w in words if w[0].lower() in "aeiou"]

print(vowels)

word_dictionary = {w:len(w) for w in words}

print(word_dictionary)

# print longest word from words

longest_word = max(words,key=len)

print(longest_word)

shortest_word = min(words,key=len)

print(shortest_word)
# write a program to chck given string is pangram

text = "The quick brown fox jumpes ovrer the lazy dog".casefold()

alphabet = "abcdefghijklmnopqrstuvwxyz"

is_pangram = True

for ch in alphabet:

    if ch not in text:

        is_pangram = False

        break

print(is_pangram)




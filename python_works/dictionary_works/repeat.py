text = "ABCABB"

word = {}

for w in text :

    if w in word:

        print(w)

        break
    else:

        word[w]=1
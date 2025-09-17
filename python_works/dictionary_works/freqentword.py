text = "this is a python program to find most recursive word this python program is simple"

char_count = {}

word = text.split(" ")

for ch in word:

    if ch in char_count:

        char_count[ch]+=1

    else:
        char_count[ch] = 1

print(char_count)

# def sorted(itreable,reverse=true,key=none)

srt_wc = sorted(char_count,reverse=True,key =char_count.get)

print(srt_wc)

# method 2

max_values = max(char_count.values())

for k,v  in char_count.items():

    if v == max_values:

        print(k,v)

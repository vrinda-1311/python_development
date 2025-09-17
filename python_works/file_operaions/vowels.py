text_path = "C:\\Users\\HP\\Desktop\\python development\\python_works\\file_operaions\\words2.txt"
vowel_text_path ="C:\\Users\\HP\\Desktop\\python development\\python_works\\file_operaions\\vowels.txt"

text_ref = open(text_path,"w")

vowel_text_path = open(vowel_text_path,"w")

vowels = "aeiou"

for w in vowels:

    if w[0] in text_ref:

        print(text_ref)


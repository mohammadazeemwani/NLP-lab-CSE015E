from nltk import word_tokenize, pos_tag

text = "I will book a ticket to read a book"
tokens = word_tokenize(text)
print(tokens)

tagged = pos_tag(tokens)
print(tagged)

print([w for w, tag in tagged if tag.startswith("NN")])



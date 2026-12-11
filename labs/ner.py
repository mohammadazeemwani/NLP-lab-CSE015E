from nltk import word_tokenize, pos_tag, ne_chunk

text = "Sundar Pichai works at Google in California"
tokens = word_tokenize(text)
tagged = pos_tag(tokens)
print(*tagged, sep='\n')

tree = ne_chunk(tagged)
print(tree)

for chunk in tree:
    if hasattr(chunk, "label"):
        print(chunk.label(), " ".join(word for word, tag in chunk))

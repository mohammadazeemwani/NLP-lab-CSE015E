# named entity recognition 

from nltk import word_tokenize, pos_tag, ne_chunk

text = "yasoob studies at iust awantipora"
tokens = word_tokenize(text)
tagges = pos_tag(tokens)

print(*tagges, sep='\n')

tree = ne_chunk(tagges)

print(tree)

for chunk in tree:
	if hasattr(chunk, "label"):
		print(chunk.label(), " ".join(word for word, tag in chunk))

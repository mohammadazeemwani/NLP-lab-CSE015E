import spacy

nlp = spacy.load("en_core_web_sm")
doc = nlp("yasoob studies at iust awantipora")

print(*[(token.text, token.tag_) for token in doc], sep='\n')

print([token.text for token in doc if token.tag_.startswith("NN")])

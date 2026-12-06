import spacy

nlp = spacy.load("en_core_web_sm")
doc = nlp("I will book a ticket to read a book")

print([(token.text, token.tag_) for token in doc])

print([token.text for token in doc if token.tag_.startswith("NN")])

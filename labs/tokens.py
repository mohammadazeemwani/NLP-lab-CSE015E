from nltk import sent_tokenize, word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer

text = "He studies daily. She was studying yesterday."

print(sent_tokenize(text))
print(word_tokenize(text))

for w in ["studies", "studying", "was"]:
    print(w, PorterStemmer().stem(w), WordNetLemmatizer().lemmatize(w, pos="v"))

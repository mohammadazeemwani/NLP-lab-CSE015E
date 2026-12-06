from nltk import word_tokenize
from nltk.corpus import stopwords

stop = set(stopwords.words("english"))
print("the" in stop, "movie" in stop)

text = "This is not a good movie"
tokens = word_tokenize(text)
print(tokens)

print("\nContent words:")
print([w for w in tokens if w.lower() not in stop])

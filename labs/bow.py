from sklearn.feature_extraction.text import CountVectorizer

docs = ["the cat sat on the mat", "the dog sat on the log"]
v = CountVectorizer()
X = v.fit_transform(docs)
print(v.get_feature_names_out())
print(X.toarray())

print(v.transform(["the cat saw the cat"]).toarray())

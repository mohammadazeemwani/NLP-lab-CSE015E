from sklearn.feature_extraction.text import TfidfVectorizer

docs = ["the cat sat on the mat", "the dog sat on the log"]
v = TfidfVectorizer()
X = v.fit_transform(docs)
print(v.get_feature_names_out())
print(v.idf_.round(2))
print(X.toarray().round(2))

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from sklearn.metrics.pairwise import cosine_similarity

docs = ["cat chases mouse", "cat and kitten play with mouse",
        "stock market falls", "investors sell stock as market drops"]
v = TfidfVectorizer(stop_words="english")
X = v.fit_transform(docs)
print(v.get_feature_names_out())
print(X.toarray().round(2))

topics = TruncatedSVD(n_components=2, random_state=0).fit_transform(X)
print(topics.round(2))

print(cosine_similarity(topics).round(2))

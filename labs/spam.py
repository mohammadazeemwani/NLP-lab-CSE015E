import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

df = pd.read_csv("spam.csv")
print(df.head())
print(df["Category"].value_counts())

X_train, X_test, y_train, y_test = train_test_split(
    df["Message"], df["Category"], test_size=0.2, random_state=0)

model = make_pipeline(TfidfVectorizer(), MultinomialNB())
model.fit(X_train, y_train)
print(model.score(X_test, y_test))
print(model.predict(["You won a free prize, click now", "Are we meeting for lunch tomorrow"]))

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

df = pd.read_csv("complaints.csv")
print(df.shape)
print(df["Product"].value_counts().head())

X_train, X_test, y_train, y_test = train_test_split(
    df["Consumer complaint narrative"], df["Product"], test_size=0.2, random_state=0)
print(len(X_train), len(X_test))

model = make_pipeline(TfidfVectorizer(), LogisticRegression(max_iter=1000))
model.fit(X_train, y_train)
print(model.score(X_test, y_test))
print(model.predict(["I was charged twice on my credit card"]))


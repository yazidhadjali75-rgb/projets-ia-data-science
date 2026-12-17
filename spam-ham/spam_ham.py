from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split

df = pd.read_csv(Path(__file__).parent / "SMSSpamCollection", sep="\t", names=["label", "message"])

print(df.head())
print(df["label"].value_counts())

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df["message"])
y = df["label"]

from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

model = MultinomialNB()
model.fit(X_train, y_train)

print(classification_report(y_test, model.predict(X_test)))
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.svm import LinearSVC
from sklearn.metrics import classification_report, accuracy_score
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("./data/amazon_reviews_processed_data.csv")
df = df.dropna(subset=["review"])


# Assuming your reviews are in a DataFrame called df under 'review' column
vectorizer = TfidfVectorizer(
    max_features=5000,  # optional, limits vocab size
    stop_words="english",  # remove common English stopwords
)

X = vectorizer.fit_transform(df["review"])  # Numerical representation


le = LabelEncoder()
y = le.fit_transform(df["sentiments"])  # Or 'issue_type', depending on your target


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearSVC()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))


model = LogisticRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print("Logistic regeression Accuracy:", accuracy_score(y_test, y_pred))
print(
    "\Logistic regeression Report:\n",
    classification_report(y_test, model.predict(X_test)),
)

model = RandomForestClassifier()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print("Random Forest Accuracy:", accuracy_score(y_test, y_pred))
print(
    "\Random Forest Report:\n",
    classification_report(y_test, model.predict(X_test)),
)

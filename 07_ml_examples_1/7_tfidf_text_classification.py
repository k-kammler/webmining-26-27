"""Optional: Zu welcher Newsgroup gehört ein Text? TF-IDF und kNN, Folien 307-309."""
from sklearn.datasets import fetch_20newsgroups
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

# Die drei Themen von Folie 309. scikit-learn lädt die Beiträge beim ersten Lauf herunter.
articles = fetch_20newsgroups(
    subset="all", categories=["sci.space", "sci.electronics", "talk.religion.misc"],
    remove=("headers", "footers", "quotes"),
)
texts = articles.data  # Rohtexte; daraus werden unten die Merkmale X.
y = articles.target  # y: Newsgroup pro Text (Ziel, als Zahl codiert).
train_texts, test_texts, y_train, y_test = train_test_split(
    texts, y, test_size=0.3, random_state=42, stratify=y
)

# Bei Iris war jede Spalte ein Messwert. Hier ist jede Spalte ein Wort.
# TF-IDF gewichtet Wörter höher, die in einem Beitrag häufig, im gesamten Korpus selten sind.
vectorizer = TfidfVectorizer(stop_words="english")
# X_train und X_test enthalten die Wortgewichte (Merkmale) der Texte.
X_train = vectorizer.fit_transform(train_texts)
X_test = vectorizer.transform(test_texts)  # Dasselbe Vokabular für neue Texte verwenden.

# Beiträge ohne bekannte Wörter haben einen leeren Vektor.
has_words = X_train.getnnz(axis=1) > 0
model = KNeighborsClassifier(n_neighbors=3, metric="cosine")
model.fit(X_train[has_words], y_train[has_words])

# Ändere diesen Satz. Die drei nächsten Beiträge stimmen über sein Thema ab.
text = "A spacecraft is in orbit around the moon."
query = vectorizer.transform([text])
if query.nnz:
    category = model.predict(query)[0]
    print(text, "| Newsgroup:", articles.target_names[category])
else:
    print("Keines der Wörter kommt im Trainingsvokabular vor. Keine Vorhersage.")

has_words = X_test.getnnz(axis=1) > 0
print(f"Testtexte mit bekannten Wörtern: {has_words.sum()} von {len(test_texts)}")
if has_words.any():
    print(f"Accuracy für diese Texte: {model.score(X_test[has_words], y_test[has_words]):.1%}")

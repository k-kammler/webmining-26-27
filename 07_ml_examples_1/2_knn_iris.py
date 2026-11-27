"""Welche Iris-Art haben die nächsten Nachbarn einer unbekannten Blume? Folien 204-206 und 212."""
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

# Für jede Iris-Blume wurden Länge und Breite von Kelchblatt und Kronblatt in cm gemessen.
iris = load_iris(as_frame=True)
X = iris.data  # X: vier Messwerte pro Blume (Merkmale).
y = iris.target_names[iris.target]  # y: Blumenart pro Blume (Ziel).
# 70 % der Blumen dienen als bekannte Beispiele. 30 % bleiben zum Prüfen übrig.
# stratify erhält die Artenverteilung, der feste Zufallsstart macht die Auswahl wiederholbar.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

# Wie auf Folie 212: k gibt an, wie viele Nachbarn abstimmen.
# Die möglichen Arten kennt das Modell aus y_train.
k = 3
model = KNeighborsClassifier(n_neighbors=k)
model.fit(X_train, y_train)

# Die erste Testblume entspricht dem grünen Punkt auf Folie 204.
flower = X_test.iloc[[0]]
print("Messwerte der Testblume:")
print(flower.to_string(index=False))

# kNN vergleicht alle vier Messwerte mit dem euklidischen Abstand.
distances, positions = model.kneighbors(flower)
neighbors = X_train.iloc[positions[0]].copy()
neighbors["Art"] = y_train[positions[0]]
neighbors["Abstand (cm)"] = distances[0].round(2)
print("Nächste Trainingsblumen:")
print(neighbors.to_string(index=False))

# Die häufigste Art in der Nachbartabelle ist die Vorhersage für diese Blume.
print("Vorhersage:", model.predict(flower)[0], "| tatsächliche Art:", y_test[0])
print(f"Accuracy auf allen Testblumen: {model.score(X_test, y_test):.1%}")

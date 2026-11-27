"""Welcher Split trennt die Ausflugstage? Wie sieht ein Decision Tree für Iris aus? Folien 208-212."""
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree


def gini(labels):
    # Hat eine Klasse den Anteil p, zieht man sie zweimal mit Wahrscheinlichkeit p**2.
    # Über alle Klassen ergibt die Summe die Chance auf gleiche Klassen (mit Zurücklegen).
    # Der Rest ist die Chance auf zwei verschiedene Klassen: die Gini impurity.
    proportions = labels.value_counts(normalize=True)
    return 1 - (proportions ** 2).sum()


# Die fünf Tage von Folie 208. Vor dem Split: 1 - (3/5)**2 - (2/5)**2 = 0,48.
weather = pd.DataFrame({
    "Wetter": ["Sonnig", "Regnerisch", "Bewölkt", "Regnerisch", "Bewölkt"],
    "Windig": ["Nein", "Ja", "Nein", "Ja", "Ja"],
    "Ausflug": ["Ja", "Nein", "Ja", "Nein", "Ja"],
})
print("Gini impurity vor dem Split:", round(gini(weather["Ausflug"]), 3))

# Wie auf Folie 209 zählt jede Gruppe im Verhältnis zu ihrer Größe.
# Nach Wetter getrennt sind alle Gruppen eindeutig. Gilt das auch für Wind?
for feature in ["Wetter", "Windig"]:
    weighted_gini = 0
    for value, group in weather.groupby(feature, sort=False):
        impurity = gini(group["Ausflug"])
        weighted_gini += len(group) / len(weather) * impurity
        print(feature, value, group["Ausflug"].tolist(), "| Gini:", round(impurity, 3))
    print("Gewichtete Gini impurity:", round(weighted_gini, 3))

# Bei Iris sucht CART nach Messwerten, an denen es die Blumen in zwei Gruppen teilen kann.
iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.3, random_state=42, stratify=iris.target
)
tree = DecisionTreeClassifier(random_state=42)
tree.fit(X_train, y_train)
print(f"Accuracy auf den Testblumen: {tree.score(X_test, y_test):.1%}")

# Für die Darstellung genügen die ersten Entscheidungen des Baums.
plt.figure(figsize=(12, 6))
plot_tree(tree, max_depth=2, feature_names=iris.feature_names, class_names=iris.target_names, filled=True)
plt.tight_layout()
plt.show()

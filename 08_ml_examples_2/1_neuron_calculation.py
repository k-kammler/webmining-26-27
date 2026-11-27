"""Wie wird aus vier Eingaben eine Entscheidung? Folien 228-232."""
import numpy as np
from sklearn.datasets import load_iris


def step(score, threshold=0):
    # Auf Folie 231 überschneiden sich die beiden Bedingungen. Hier gilt +1 ab der Schwelle.
    return +1 if score >= threshold else -1


# Eingaben und Gewichte von Folie 231. Jedes Gewicht gehört zur Eingabe an derselben Stelle.
inputs = np.array([5, 12, 30, 2])
weights = np.array([1, 2, 5, 12])
products = inputs * weights
score = products.sum()  # 5 + 24 + 150 + 24 = 203
print("Einzelprodukte:", products, "| Summe:", score)

# Die Summe ist eine Zahl. Die Step Function macht daraus eine von zwei Klassen.
for threshold in [0, 203, 204]:
    print(f"Schwelle {threshold}, Ausgabe {step(score, threshold):+d}")

# Kann die Kronblattlänge Setosa (-1) von den anderen Iris-Arten (+1) trennen?
# Als erste Regel probieren wir: ab 4 cm andere Art. Das ergibt den Score Länge - 4.
# Wir prüfen die Regel an der Versicolor-Blume mit dem kürzesten Kronblatt.
iris = load_iris(as_frame=True)
species = iris.target_names[iris.target]
petal_length = iris.data.loc[species == "versicolor", "petal length (cm)"].min()
weight, bias = 1.0, -4.0
score = weight * petal_length + bias
print(f"Versicolor | {petal_length:g} cm, Score {score:g}, Vorhersage {step(score):+d}, Ziel +1")

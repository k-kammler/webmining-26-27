"""Wie lernt ein Perceptron aus einer falschen Vorhersage? Folien 233-235."""
from sklearn.datasets import load_iris


def weight_change(x, target, prediction, learning_rate):
    return learning_rate * (target - prediction) * x


# Die Rechnung von Folie 235 für eine zu niedrige Vorhersage.
x, target, prediction = 0.5, +1, -1
print("Folie 235 | (Vorhersage - Ziel) * x =", (prediction - target) * x)

# Bei positivem x muss das Gewicht steigen, damit die nächste Vorhersage höher ausfällt.
# Um die Korrektur wie auf Folie 233 zu addieren, brauchen wir das umgekehrte Vorzeichen.
delta = weight_change(x, target, prediction, learning_rate=1)
print(f"Korrektur zum Addieren: {delta:+g}")

# Jetzt dieselbe Frage für die Blume aus Beispiel 1. Die Anfangsregel lautet:
# Ab 4 cm Kronblattlänge sagen wir "andere Art" (+1) vorher, darunter "Setosa" (-1).
iris = load_iris(as_frame=True)
species = iris.target_names[iris.target]
petal_length = iris.data.loc[species == "versicolor", "petal length (cm)"].min()
target = +1  # Die Blume ist Versicolor.
weight, bias = 1.0, -4.0
score = weight * petal_length + bias
prediction = +1 if score >= 0 else -1
print(f"Versicolor | {petal_length:g} cm, Score {score:g}, Vorhersage {prediction:+d}, Ziel {target:+d}")

# Ein Lernschritt. Die Learning Rate 0,1 bestimmt die Größe der Korrektur.
# Der Bias wird zur Summe addiert und hat daher den Eingabewert 1.
learning_rate = 0.1
weight += weight_change(petal_length, target, prediction, learning_rate)
bias += weight_change(1, target, prediction, learning_rate)

score = weight * petal_length + bias
prediction = +1 if score >= 0 else -1
print(f"Nach dem Update | Gewicht {weight:g}, Bias {bias:g}, Score {score:g}, Vorhersage {prediction:+d}")

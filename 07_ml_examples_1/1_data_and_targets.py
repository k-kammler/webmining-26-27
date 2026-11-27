"""Was sind Merkmale und was ist das Ziel einer Vorhersage? Folien 202 und 212."""
import pandas as pd
from sklearn.datasets import load_iris

# Auf Folie 202 beschreibt jede Zeile einen Tag. "Ausflug" ist die bekannte Antwort.
weather = pd.DataFrame([
    ["Sonnig",     "Warm", "Nein", "Ja"],
    ["Regnerisch", "Kühl", "Ja",   "Nein"],
    ["Bewölkt",    "Mild", "Nein", "Ja"],
    ["Regnerisch", "Kalt", "Ja",   "Nein"],
    ["Bewölkt",    "Mild", "Ja",   "Ja"],
], columns=["Wetter", "Temperatur", "Windig", "Ausflug"])
print(weather.to_string(index=False))

# Auf Folie 212 ist jede Zeile eine Blume. Die vier Merkmale sind Länge und
# Breite von Kelchblatt (sepal) und Kronblatt (petal) in cm. Das Ziel ist die Art.
iris = load_iris(as_frame=True)
X = iris.data  # X: vier Messwerte pro Blume (Merkmale).
y = iris.target_names[iris.target]  # y: Blumenart pro Blume (Ziel).
flowers = X.copy()
flowers["Art"] = y
# Zwei echte Blumen pro Art genügen, um die Tabelle zu lesen.
print(flowers.groupby("Art", sort=False).head(2).to_string(index=False))

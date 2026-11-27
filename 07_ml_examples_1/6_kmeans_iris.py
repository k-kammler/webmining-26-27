"""Welche Blumen gruppiert K-Means allein anhand ihrer Messwerte? Folien 215-220."""
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.datasets import load_iris

iris = load_iris(as_frame=True)
X = iris.data  # X: vier Messwerte pro Blume (Merkmale).
# k ist hier die gewünschte Anzahl der Gruppen. Zum Einstieg drei wie auf Folie 220.
k = 3
model = KMeans(n_clusters=k, random_state=42)
clusters = model.fit_predict(X)  # K-Means lernt nur aus X, ohne Zielwerte y.

# Erst nach dem Training vergleichen wir die Gruppen mit den bekannten Arten.
y = iris.target_names[iris.target]  # y: bekannte Blumenarten, nur zum Vergleich.
print(pd.crosstab(clusters, y, rownames=["Cluster"], colnames=["Art"]))

# K-Means hat alle vier Messwerte verwendet. Für die Grafik wählen wir zwei.
plt.scatter(X["petal length (cm)"], X["petal width (cm)"], c=clusters, cmap="viridis")
plt.xlabel("Kronblattlänge (cm)")
plt.ylabel("Kronblattbreite (cm)")
plt.title(f"Iris: {k} Cluster")
plt.show()

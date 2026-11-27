"""Welche Blumen gruppiert K-Means allein anhand ihrer Messwerte? Folien 215-220."""
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.datasets import load_iris

iris = load_iris(as_frame=True)
flowers = iris.data
# k ist hier die gewünschte Anzahl der Gruppen. Zum Einstieg drei wie auf Folie 220.
k = 3
model = KMeans(n_clusters=k, random_state=42)
clusters = model.fit_predict(flowers)

# Erst nach dem Training vergleichen wir die Gruppen mit den bekannten Arten.
species = iris.target_names[iris.target]
print(pd.crosstab(clusters, species, rownames=["Cluster"], colnames=["Art"]))

# K-Means hat alle vier Messwerte verwendet. Für die Grafik wählen wir zwei.
plt.scatter(flowers["petal length (cm)"], flowers["petal width (cm)"], c=clusters, cmap="viridis")
plt.xlabel("Kronblattlänge (cm)")
plt.ylabel("Kronblattbreite (cm)")
plt.title(f"Iris: {k} Cluster")
plt.show()

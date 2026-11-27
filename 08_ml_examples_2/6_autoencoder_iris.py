"""Optional: Lassen sich vier Iris-Messwerte aus zwei Zahlen rekonstruieren? Folien 249-250."""
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from tensorflow import keras

iris = load_iris()
X_train, X_test = train_test_split(iris.data, test_size=0.3, random_state=42)
scaler = StandardScaler()
train = scaler.fit_transform(X_train)

# Der Encoder verdichtet vier Messwerte auf zwei Zahlen. Der Decoder versucht,
# daraus die vier Messwerte wiederherzustellen. Das Lernziel ist die Eingabe selbst.
autoencoder = keras.Sequential([
    keras.Input(shape=(4,)),
    keras.layers.Dense(2, activation="tanh"),
    keras.layers.Dense(4),
])
autoencoder.compile(optimizer="adam", loss="mse")
autoencoder.fit(train, train, epochs=100, batch_size=10, verbose=0)

# Für eine zurückgehaltene Blume beide Werte in cm nebeneinander ansehen.
flower = X_test[:1]
reconstruction = autoencoder.predict(scaler.transform(flower), verbose=0)
restored = scaler.inverse_transform(reconstruction)
print(pd.DataFrame({"Messung (cm)": flower[0], "Rekonstruktion (cm)": restored[0]},
                   index=iris.feature_names).round(2))

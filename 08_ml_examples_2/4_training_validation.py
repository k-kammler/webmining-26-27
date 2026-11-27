"""Optional: Lernt das Iris-Netz auch für neue Blumen? Folien 238 und 244."""
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from tensorflow import keras

iris = load_iris()
X_train, X_validation, y_train, y_validation = train_test_split(
    iris.data, iris.target, test_size=0.3, random_state=42
)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_validation = scaler.transform(X_validation)

# Gleiche Architektur wie auf Folie 243. Hier beobachten wir nach jeder Epoche
# auch den Fehler auf Blumen, deren Messwerte beim Training zurückgehalten wurden.
keras.utils.set_random_seed(42)
model = keras.Sequential([
    keras.Input(shape=(4,)),
    keras.layers.Dense(10, activation="relu"),
    keras.layers.Dense(3, activation="softmax"),
])
learning_rate = 0.001  # Für einen zweiten Lauf nur diesen Wert ändern.
model.compile(optimizer=keras.optimizers.Adam(learning_rate=learning_rate),
              loss="categorical_crossentropy")
history = model.fit(
    X_train, keras.utils.to_categorical(y_train, 3),
    validation_data=(X_validation, keras.utils.to_categorical(y_validation, 3)),
    epochs=100, batch_size=10, verbose=0,
)

epochs = range(1, len(history.history["loss"]) + 1)
plt.plot(epochs, history.history["loss"], label="Training")
plt.plot(epochs, history.history["val_loss"], label="Validierung")
plt.xlabel("Epoche")
plt.ylabel("Categorical Cross-Entropy")
plt.legend()
plt.show()

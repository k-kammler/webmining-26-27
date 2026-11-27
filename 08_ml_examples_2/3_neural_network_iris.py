"""Wie bestimmt ein Neural Network die Iris-Art aus vier Messwerten? Folie 243."""
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from tensorflow import keras

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.3, random_state=42
)

# Mittelwert und Standardabweichung aus den Trainingsblumen bestimmen.
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)
# One-Hot Encoding: Aus der Klassen-ID 1 wird z. B. [0, 1, 0].
targets = keras.utils.to_categorical(y_train, num_classes=3)

# Aus vier Messwerten berechnen zehn Neuronen mit ReLU ihre Ausgaben. Softmax liefert einen Wert je Art.
# ReLU setzt negative Werte auf null. So kann das Netz geknickte Klassengrenzen lernen.
model = keras.Sequential([
    keras.Input(shape=(4,)),
    keras.layers.Dense(10, activation="relu"),
    keras.layers.Dense(3, activation="softmax"),
])
model.compile(optimizer="adam", loss="categorical_crossentropy")
model.fit(X_train, targets, epochs=100, batch_size=10, verbose=0)

probabilities = model.predict(X_test, verbose=0)
# Der größte der drei Softmax-Werte bestimmt die Art der Blume.
predicted = np.argmax(probabilities, axis=1)
print("Erste Testblume:", iris.target_names[predicted[0]], "| tatsächliche Art:", iris.target_names[y_test[0]])
print(f"Accuracy: {np.mean(predicted == y_test):.1%}")

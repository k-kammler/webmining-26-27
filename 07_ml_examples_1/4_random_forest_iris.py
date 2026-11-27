"""Wie gut erkennen kNN, Decision Tree und Random Forest bekannte und neue Blumen? Folien 211-212."""
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier

iris = load_iris(as_frame=True)
X = iris.data  # X: vier Messwerte pro Blume (Merkmale).
y = iris.target_names[iris.target]  # y: Blumenart pro Blume (Ziel).
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

# Ein Random Forest kombiniert viele Bäume. Jeder sieht eine eigene Stichprobe
# der Trainingsblumen. Folie 212 vergleicht 100 Bäume mit einem Baum und kNN.
models = {
    "k-Nearest Neighbors": KNeighborsClassifier(n_neighbors=3),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
}
# Training: bekannte Blumen. Test: Blumen, die beim Lernen nicht verwendet wurden.
# Deutlich bessere Trainingswerte können auf Overfitting hindeuten.
# Ein einzelner kleiner Testdatensatz reicht aber nicht für ein sicheres Urteil.
for name, model in models.items():
    model.fit(X_train, y_train)
    # score prüft die Vorhersagen, ohne das Modell erneut zu trainieren.
    train_accuracy = model.score(X_train, y_train)
    test_accuracy = model.score(X_test, y_test)
    print(f"{name}: Training {train_accuracy:.1%} | Test {test_accuracy:.1%}")

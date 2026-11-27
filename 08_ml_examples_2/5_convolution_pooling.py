"""Optional: Wie erkennt ein Filter die Kante in einem Bild? Folien 246-248."""
import matplotlib.pyplot as plt
import numpy as np

# Ein Bild mit einer senkrechten Kante: links schwarz (0), rechts weiß (1).
image = np.array([[0, 0, 0, 1, 1, 1]] * 6)
kernel = np.array([[-1, 0, 1],
                   [-1, 0, 1],
                   [-1, 0, 1]])

# Das 3x3-Fenster passt an 4x4 Positionen vollständig in das 6x6-Bild.
# Der Filter vergleicht in jedem Fenster die rechte mit der linken Spalte.
filtered = np.zeros((4, 4))
for row in range(4):
    for col in range(4):
        window = image[row:row + 3, col:col + 3]
        filtered[row, col] = np.sum(window * kernel)

# Max Pooling behält für jeden 2x2-Block die stärkste Antwort.
pooled = np.zeros((2, 2))
for row in range(2):
    for col in range(2):
        block = filtered[2*row:2*row + 2, 2*col:2*col + 2]
        pooled[row, col] = block.max()

fig, axes = plt.subplots(1, 3)
for ax, matrix, title in zip(axes, [image, filtered, pooled], ["Bild", "Filterantwort", "Max Pooling"]):
    # Gleiche Helligkeit für dieselbe Filterantwort, auch nach dem Pooling.
    ax.imshow(matrix, cmap="gray", vmin=0, vmax=1 if title == "Bild" else 3)
    ax.set_title(title)
    ax.axis("off")
print("Filterantwort:\n", filtered)
print("Max Pooling:\n", pooled)
plt.show()

# Web Mining und Datenvisualisierung - Codebeispiele

Codebeispiele zur Vorlesung **Web Mining und Datenvisualisierung** (JGU Mainz, Wintersemester 2026/27).
Die Themenordner sind in der derzeitigen Lehrreihenfolge nummeriert.
Die Zahlenpräfixe der Skripte geben die empfohlene Reihenfolge innerhalb der Ordner an.
Die Seitenangaben beziehen sich auf die separat bereitgestellte Gesamtvorlesung.

| Ordner | Thema | Folien |
|---|---|---|
| [01_python_intro](01_python_intro) | Python-Einführung: Variablen, Schleifen, Listen, Funktionen, Dateien, Pandas | 59 |
| [02_scraping_examples_1](02_scraping_examples_1) | Web-Scraping I: HTML, Requests, CSS-Selektoren, Textextraktion (newspaper3k, boilerpy3) | 60-93 |
| [03_scraping_examples_2](03_scraping_examples_2) | Web-Scraping II: User Agent, Throttling, robots.txt, AJAX mit Selenium | 94-117 |
| [04_crawling_code](04_crawling_code) | Web-Crawling: Scrapy, NLTK (Tokens, N-Gramme) | 118-154 |
| [05_api_examples](05_api_examples) | APIs: JSON und XML lesen, REST-Service mit Flask, Requests | 155-195 |
| [06_llm_examples_1](06_llm_examples_1) | Große Sprachmodelle I: API-Schlüssel, `.env`, Modellliste und erster Chat-Aufruf | 253-294 (Grundlagen) |
| [07_ml_examples_1](07_ml_examples_1) | Machine Learning I mit Wetter- und Iris-Daten. k-Nearest Neighbors (kNN), Decision Tree (CART), Random Forest und K-Means. Optional Sentiment Analysis mit TextBlob und Text Classification mit TF-IDF | 196-221, 307-309 |
| [08_ml_examples_2](08_ml_examples_2) | Machine Learning II. Vom Perceptron zum Neural Network für Iris, Training und Validierung. Ergänzende Beispiele zu Convolution, Max Pooling und Autoencodern | 222-252 |
| [09_llm_examples_2](09_llm_examples_2) | Große Sprachmodelle II (Platzhalter) | 288-289 |
| [10_plots_examples](10_plots_examples) | Datenvisualisierung: Balken-, Kreis-, Linien-, Streudiagramm, Boxplot, Heatmap, Netzwerk, Sankey, Treemap, Landkarte, Streamlit | 313-350 |

Zum Einstieg in kNN auf Folie 204 die drei Nachbarn des grünen Punkts zählen.
Im [Iris-Beispiel](07_ml_examples_1/2_knn_iris.py) übernimmt eine Blume aus den
Testdaten seine Rolle. Das Skript zeigt ihre vier Messwerte in cm und die
drei Trainingsblumen, deren Stimmen die Vorhersage ergeben (Iris-Code auf Folie 212).

## Einrichtung

Die Beispiele wurden mit Python 3.12 getestet. Die Basisinstallation legt keine
exakten Paketversionen fest: pip wählt innerhalb der angegebenen Versionsgrenzen
Versionen, die zur verwendeten Python-Version passen. Das erweitert die Kompatibilität,
garantiert aber nicht, dass jedes Paket
auf jeder Python-Version und Plattform verfügbar ist. Für den vollständigen Kurs
einschließlich TensorFlow sind derzeit Python 3.12 oder 3.13 geeignet.

Im Hauptordner die virtuelle Umgebung anlegen und aktivieren. Sie verwendet die
Python-Version, mit der sie erstellt wird; die Aktivierung ändert diese Version nicht.

```bash
# Windows
python --version
python -m venv .venv
.venv\Scripts\activate
# PowerShell meldet "Ausführung von Skripts ... deaktiviert"? Dann einmalig:
# Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
# (alternativ die Eingabeaufforderung/cmd verwenden)

# Mac / Linux
# Ubuntu/Debian: falls venv fehlt, vorher: sudo apt install python3-venv
python3 --version
python3 -m venv .venv
source .venv/bin/activate
```

Die Basispakete für Python, Scraping, Crawling, APIs, LLM-Aufrufe, ML I und
Visualisierung installieren. Auch ML II, Beispiele 1, 2 und 5, benötigen nur diese Pakete.

```bash
python -m pip install -r requirements.txt
```

Für **ML II, Beispiele 3, 4 und 6**, zusätzlich TensorFlow installieren. Die folgende
Datei enthält auch die Basispakete und kann daher direkt für den vollständigen Kurs
verwendet werden:

```bash
python -m pip install -r requirements-ml.txt
```

TensorFlow ist separat aufgeführt, damit ein fehlendes TensorFlow-Paket die übrigen
Themen nicht blockiert. Es wird eine passende stabile Version aus der 2.x-Reihe
gewählt; Vorabversionen werden nicht ausdrücklich angefordert.

**Bei „No matching distribution found for tensorflow“:** Für die verwendete
Kombination aus Python-Version und Plattform gibt es möglicherweise kein passendes
Paket. Stand November 2026 unterstützt TensorFlow 2.21 Python 3.10–3.13;
für Python 3.14 werden derzeit nur Vorabversionen angeboten. Aktuelle Angaben stehen
in der [TensorFlow-Kompatibilitätstabelle](https://www.tensorflow.org/install/source_windows#tested_build_configurations)
und bei den [verfügbaren Paketen](https://pypi.org/project/tensorflow/#files).
Die Basisinstallation kann unabhängig davon genutzt werden.

Für die TensorFlow-Beispiele bei Bedarf eine **zusätzliche** Umgebung mit einem
unterstützten Python erstellen, z. B. unter Windows mit installiertem Python-Launcher:

```powershell
py -3.13 -m venv .venv-ml2
.\.venv-ml2\Scripts\python.exe -m pip install -r requirements-ml.txt
```

Ohne `py` stattdessen den vollständigen Pfad zum gewünschten Python-Interpreter
verwenden; unter macOS/Linux beispielsweise `python3.13 -m venv .venv-ml2` und
`.venv-ml2/bin/python -m pip install -r requirements-ml.txt`.
In VS Code anschließend **Python: Select Interpreter** öffnen und die gewünschte
Umgebung auswählen. Ein pip-Update allein macht ein für diese Python-Version
fehlendes TensorFlow-Paket nicht verfügbar.

Die Skripte am besten aus dem jeweiligen Ordner heraus starten, damit Dateien wie `gehalt.csv` oder `beispiel.txt` gefunden werden:

```bash
cd 01_python_intro
python 1_variablen.py
```

## Hinweise zu einzelnen Beispielen

- **01_python_intro/12_argv.py** erwartet zwei Zahlen als Argumente: `python 12_argv.py 3 9`
- **02_scraping_examples_1/test.html** ist ein einfaches HTML-Grundgerüst (mit `<div>` und `<span>`) zum Öffnen im Browser bzw. in den DevTools.
- **02_scraping_examples_1/7_extract_mac.py** ist eine Variante von `6_extract.py` für Macs, auf denen der SSL-Zertifikatsfehler auftritt.
- **03_scraping_examples_2** (Selenium): Google Chrome muss installiert sein. Zum Einstieg in Selenium zuerst `5_min_selenium.py` ausführen. Die NYT-Beispiele (`4_basic_nyt.py`, `6_ajax_nyt.py`) können vom Bot-Schutz der NYT blockiert werden (Status 403 bzw. Captcha im Browserfenster). Dann später erneut versuchen. Dasselbe Prinzip ohne Bot-Schutz zeigt `7_ajax_webscrapingdev.py` (Übungsseite web-scraping.dev). `2_throttling.py` läuft ca. 2 Minuten (10 Anfragen mit 5-20 s Pause).
- **04_crawling_code**: Die Scrapy-Spider werden mit `scrapy runspider 3_example_crawler_1.py -O quotes.json` gestartet (großes `-O` überschreibt die Datei; mit kleinem `-o` wird angehängt und die JSON-Datei ist ab dem zweiten Lauf ungültig). `scrapy crawl quotes` funktioniert nur in einem mit `scrapy startproject` angelegten Projekt. Für `1_nlp_example.py` beim ersten Start die beiden `nltk.download(...)`-Zeilen einkommentieren.
- **05_api_examples**: Zuerst `python 3_flask_example.py` starten (läuft auf `http://127.0.0.1:5000`, beenden mit Strg+C), dann in einem zweiten Terminal (dort ebenfalls das venv aktivieren) `python 4_requests_example.py` ausführen. Neu angelegte Studierende liegen nur im Speicher und sind nach einem Neustart weg. Zum Testen mit curl: `curl -H "Accept: application/json" http://127.0.0.1:5000/students/1`. In der Windows-PowerShell `curl.exe` statt `curl` schreiben: `curl` ist dort ein Alias für `Invoke-WebRequest`, das keinen Accept-Header sendet (Antwort 406 Not Acceptable); alternativ `Invoke-RestMethod -Headers @{Accept="application/json"} http://127.0.0.1:5000/students/1`.
- **06_llm_examples_1** - Den persönlichen JGU-Schlüssel in der `.env` im Hauptordner unter `KI_CHAT_API_KEY` eintragen. Dafür bei Bedarf die [Vorlage](06_llm_examples_1/.env.example) kopieren. Das erste Skript ruft die Modellliste ab, das zweite sendet eine Chatnachricht.
- **ML I** - Die Beispiele 1-4 führen von den Daten über kNN und Decision Tree zum Vergleich mit Random Forest auf Folie 212. Beispiel 6 gruppiert dieselben Blumen mit K-Means. Das optionale TF-IDF-Beispiel lädt beim ersten Start die Texte aus 20 Newsgroups herunter.
- **ML II** - In den Beispielen 1-3 erst eine Vorhersage berechnen, dann ein Gewicht korrigieren und schließlich das [Iris-Netz von Folie 243](08_ml_examples_2/3_neural_network_iris.py) trainieren. Die Beispiele 4-6 vertiefen bei Interesse Learning Curves, Convolution und Autoencoder. Für die Beispiele 3, 4 und 6 wird TensorFlow aus `requirements-ml.txt` benötigt (Installation siehe oben).
- **10_plots_examples** unter Linux (Ubuntu/Debian): Damit `plt.show()` ein Fenster öffnet, einmalig `sudo apt install python3-tk` installieren. Ohne Tkinter wird nur die PNG-Datei gespeichert.
- **10_plots_examples/10_map.py** lädt die Erdbebendaten aus dem Internet. Für `fig.write_image(...)` braucht kaleido einen installierten Chrome (oder Chromium/Edge). Falls keiner vorhanden ist, einmalig `plotly_get_chrome` im aktivierten Environment ausführen.
- **10_plots_examples/14_gui_example.py** wird mit `streamlit run 14_gui_example.py` gestartet. Beim allerersten Start fragt Streamlit im Terminal nach einer E-Mail-Adresse - das Feld leer lassen und Enter drücken. Danach öffnet sich die App im Browser (http://localhost:8501); beenden mit Strg+C.

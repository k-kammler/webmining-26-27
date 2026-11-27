"""Wie misst TextBlob Polarity und Subjectivity? Folien 213-214."""
from textblob import TextBlob

# Die englische Fassung von "Ich liebe dieses Produkt!" lässt sich direkt auswerten.
# Wer die Übersetzung ausprobieren möchte, kann sie bei bestehender Internetverbindung abrufen.
review = "I love this product!"
# from deep_translator import GoogleTranslator
# review = GoogleTranslator(source="de", target="en").translate("Ich liebe dieses Produkt!")

# Polarity gibt die Richtung der Bewertung an (-1 negativ, +1 positiv).
# Subjectivity beschreibt, wie stark die Wortwahl eine Meinung ausdrückt (0 bis 1).
# TextBlob mittelt die Lexikonwerte der erkannten Ausdrücke. Ohne Treffer ergibt sich 0.
# "love" hat den Wert 0.6. "not love" ändert die Polarity, die Subjectivity bleibt 0.6.
reviews = [review, "I hate this product!", "I do not love this product!", "The box contains two cables."]
print(f"{'Text':30} {'Polarity':>8} {'Subjectivity':>12}")
for text in reviews:
    sentiment = TextBlob(text).sentiment
    print(f"{text:30} {sentiment.polarity:+8.2f} {sentiment.subjectivity:12.2f}")

# Joey the Passion · Deckarchiv

Vergleich.html im Browser öffnen. Die Zahlen über den Tabellen beziehen sich auf den ganzen Bereich, auch bei aktiver Suche. Für eine einzelne Deckliste auf beiden Seiten dasselbe Deck wählen. `AsbisDeck2026.ydc` (früher `Laptop.ydc`) stammt aus der aktiven `deck.ydc` des Laptops. Asbi hat Spieler und Jahr 2026 bestätigt. Ein späterer Stand ist möglich. Die übrigen Dateien stammen aus Power of Chaos Common. Jahreszahlen in Namen belegen keine zeitliche Abstammung.

## Weitere Stände
Neue .ydc unter einem eindeutigen Namen in Decks ablegen und im Archivordner `python3 vergleich.py` ausführen. Anschließend Änderungen mit Git festhalten. Python 3 benötigt keine Zusatzpakete.

Die ersten acht Bytes bleiben uninterpretiert. Danach folgen Hauptdeck, Fusion und Side Deck mit jeweils einer Anzahl und entsprechend vielen IDs, alles vorzeichenlose 16-Bit-Zahlen in Little Endian. Der Vergleich zählt Kopien je Bereich unabhängig von ihrer Reihenfolge.

Karten.csv enthält die zuordenbaren Datensätze der lokalen data.dat, auch ungenutzte Einträge. [Yugipedia](https://yugipedia.com/wiki/Yu-Gi-Oh%21_Power_of_Chaos%3A_Joey_the_Passion) nennt 771 spielbare Karten. Der Katalog ist keine Freischaltliste. Namen und Werte stammen aus der Installation, die Bitfelder für Typ und Werte wurden anhand bekannter Karten erschlossen. Fehlende Passwörter bleiben leer. Beim Import Passwort als Text behandeln.

Optional erzeugt `python3 katalog.py "/Pfad/zur/data.dat"` den Katalog für diese Spielversion neu. Archivaufbau und Tabellenpositionen sind versionsabhängig.

## Unbekannte Stände vergleichen

`python3 einordnen.py datei1.ydc datei2.ydc` liest die Dateien ohne Import. Die Trefferquote zählt gemeinsame Kopien je Bereich und teilt durch die Summe der jeweils größeren Bereichsgrößen. Eine separate Quote gilt nur fürs Hauptdeck. Bytegleich prüft zusätzlich die Reihenfolge.

Zeitstempel.csv dokumentiert die Änderungszeiten der inhaltsgleichen Originale bei der Bestandsaufnahme. Kopieren oder erneutes Speichern kann sie verändern. Die Reihenfolge 2020 → 2023V4 → 2024V0 → 2024V1 → 2025 → 2026 ist eine Arbeitshypothese. Bei unbekannten Decks zählt das Skript pro Intervall, wie viele Änderungen über den direkten Weg hinaus nötig wären. Ein Austausch, Einfügen oder Entfernen zählt je Bereich einmal. Null bedeutet, dass der Stand auf einem kürzesten Weg liegt. Das beweist weder Datum noch Abstammung. Auch unabhängige Varianten können ähnlich sein.

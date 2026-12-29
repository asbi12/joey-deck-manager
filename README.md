# Joey the Passion · Deckarchiv

Vergleich.html im Browser öffnen. Die Zahlen über den Tabellen beziehen sich auf den ganzen Bereich, auch bei aktiver Suche. Für eine einzelne Deckliste auf beiden Seiten dasselbe Deck wählen. Laptop.ydc ist eine Kopie der aktiven deck.ydc. Die übrigen Dateien stammen aus Power of Chaos Common. Jahreszahlen in Namen belegen keine zeitliche Abstammung.

## Weitere Stände
Neue .ydc unter einem eindeutigen Namen in Decks ablegen und im Archivordner `python3 vergleich.py` ausführen. Anschließend Änderungen mit Git festhalten. Python 3 benötigt keine Zusatzpakete.

Die ersten acht Bytes bleiben uninterpretiert. Danach folgen Hauptdeck, Fusion und Side Deck mit jeweils einer Anzahl und entsprechend vielen IDs, alles vorzeichenlose 16-Bit-Zahlen in Little Endian. Der Vergleich zählt Kopien je Bereich unabhängig von ihrer Reihenfolge.

Karten.csv enthält die zuordenbaren Datensätze der lokalen data.dat, auch ungenutzte Einträge. [Yugipedia](https://yugipedia.com/wiki/Yu-Gi-Oh%21_Power_of_Chaos%3A_Joey_the_Passion) nennt 771 spielbare Karten. Der Katalog ist keine Freischaltliste. Namen und Werte stammen aus der Installation, die Bitfelder für Typ und Werte wurden anhand bekannter Karten erschlossen. Fehlende Passwörter bleiben leer. Beim Import Passwort als Text behandeln.

Optional erzeugt `python3 katalog.py "/Pfad/zur/data.dat"` den Katalog für diese Spielversion neu. Archivaufbau und Tabellenpositionen sind versionsabhängig.

# Joey the Passion · Deckarchiv

[Vergleich.html](Vergleich.html) lokal im Browser öffnen. Die Zahlen über den Tabellen beziehen sich auf den ganzen Bereich, auch bei aktiver Suche. Für eine einzelne Deckliste auf beiden Seiten dasselbe Deck wählen.

## Asbis Deckreihe

2020 → 2023HDD1 → 2023HDD2 → 2023V4 → 2024V0 → 2024V1 → 2025 → 2026

Die beiden HDD-Funde stammen aus einem Festplattenbackup von 2023. Das Jahr bezeichnet das Backup. Die Reihenfolge vor `AsbisDeck2023V4` ergibt sich aus dem Kartenvergleich. Die genauen Speicherdaten sind unbekannt.

| Archivdatei | Originalname | Einordnung |
|---|---|---|
| [AsbisDeck2023HDD1.ydc](Decks/AsbisDeck2023HDD1.ydc) | `deck - Kopie.ydc` | Teilt mit 2020 noch 73 von 80 Hauptdeckkarten und alle elf Fusionen. |
| [AsbisDeck2023HDD2.ydc](Decks/AsbisDeck2023HDD2.ydc) | `deck.ydc` | Enthält über alle Bereiche hinweg den Kartenbestand von 2023V4 plus Großes Schild Gardna. Sieben Karten wechseln zwischen Hauptdeck und Side Deck. |

`deck.ydc.bak` entspricht bis auf die Kartenreihenfolge `AsbisDeck2025.ydc`. Der 2026er-Stand [AsbisDeck2026.ydc](Decks/AsbisDeck2026.ydc) (früher `Laptop.ydc`) stammt aus der aktiven `deck.ydc` des Laptops. Asbi hat Spieler und Jahr bestätigt. Die älteren Asbi-Stände außerhalb des HDD-Backups stammen aus Power of Chaos Common.

### Spielvariante 2026 ohne verbotene Karten

[AsbisDeck2026OhneVerbotene.ydc](Decks/AsbisDeck2026OhneVerbotene.ydc) (ursprünglich `deck_20261129.ydc`) ist dasselbe Deck mit aktivierter Verbotsliste. Das Spiel entfernt sechs Karten aus dem Hauptdeck, sodass 74 von 80 bleiben. Die acht Fusionen und alle 14 Karten im Side Deck bleiben gleich.

Es entfallen Cyberdose, Überläufer, Harpies Staubwedel, Qual der Wahl, Raigeki und Kaiserlicher Befehl. Die Variante ist im Vergleich auswählbar und zählt bei der zeitlichen Einordnung nicht als eigener Entwicklungsschritt.

## Weitere Stände
Neue .ydc unter einem eindeutigen Namen in Decks ablegen und im Archivordner `python3 vergleich.py` ausführen. Anschließend Änderungen mit Git festhalten. Python 3 benötigt keine Zusatzpakete.

Die ersten acht Bytes bleiben uninterpretiert. Danach folgen Hauptdeck, Fusion und Side Deck mit jeweils einer Anzahl und entsprechend vielen IDs, alles vorzeichenlose 16-Bit-Zahlen in Little Endian. Der Vergleich zählt Kopien je Bereich unabhängig von ihrer Reihenfolge.

Karten.csv enthält die zuordenbaren Datensätze der lokalen data.dat, auch ungenutzte Einträge. [Yugipedia](https://yugipedia.com/wiki/Yu-Gi-Oh%21_Power_of_Chaos%3A_Joey_the_Passion) nennt 771 spielbare Karten. Der Katalog ist keine Freischaltliste. Namen und Werte stammen aus der Installation, die Bitfelder für Typ und Werte wurden anhand bekannter Karten erschlossen. Fehlende Passwörter bleiben leer. Beim Import Passwort als Text behandeln.

Optional erzeugt `python3 katalog.py "/Pfad/zur/data.dat"` den Katalog für diese Spielversion neu. Archivaufbau und Tabellenpositionen sind versionsabhängig.

## Unbekannte Stände vergleichen

`python3 einordnen.py datei1.ydc datei2.ydc` liest die Dateien ohne Import. Die Trefferquote zählt gemeinsame Kopien je Bereich und teilt durch die Summe der jeweils größeren Bereichsgrößen. Eine separate Quote gilt nur fürs Hauptdeck. Bytegleich prüft zusätzlich die Reihenfolge.

[Zeitstempel.csv](Zeitstempel.csv) dokumentiert die Änderungszeiten und SHA-256-Prüfsummen der Quelldateien bei der Bestandsaufnahme. Bei den HDD-Funden und der Spielvariante stammen die Zeitstempel vom 29.12.2026 aus dem Downloadordner. Kopieren oder erneutes Speichern kann sie verändern.

Die Reihenfolgen sind Arbeitshypothesen. Bei unbekannten Decks zählt das Skript pro Intervall, wie viele Änderungen über den direkten Weg hinaus nötig wären. Ein Austausch, Einfügen oder Entfernen zählt je Bereich einmal. Null bedeutet, dass der Stand auf einem kürzesten Weg liegt. Das beweist weder Datum noch Abstammung. Auch unabhängige Varianten können ähnlich sein.

## Carls Deckreihe

`deck_Carl` (2019) → `CarlDeck_2024-10` → `CarlDeck2026` ist die plausible Reihenfolge. Der mittlere Stand stammt von Carls PC. Oktober 2024 steht im Dateinamen und ist zeitlich unbestätigt. Der lokale Änderungszeitpunkt der Downloadkopie belegt kein Erstellungsdatum.

Der Fund teilt 72 von 80 Hauptdeckkarten mit 2019 und 78 mit 2026. Wie 2019 enthält er dreimal Negate Attack im Hauptdeck. Alle sechs Fusionen stimmen mit 2026 überein. Im Vergleich zum Fund liegen 2026 Fire Sorcerer im Hauptdeck sowie Parasite Paracide und eine Kopie von Negate Attack im Side Deck. Burning Land, Respect Play und The Emperor's Holiday ersetzen im Gesamtbestand Greenkappa, Magic-Arm Shield und Cannon Soldier.

## Eigenentwürfe

[KI-FINAL-Exodia · Exodia, die Generierte](Themen/KI-FINAL-Exodia.md) ist ein separat erstelltes Testdeck. Es gehört zu keiner historischen Spielerreihe.

Der Klassiker [FINAL-Exdodia](Decks/FINAL-Exdodia.ydc) behält seinen historischen Dateinamen. [Vergleich beider Versionen](Themen/KI-FINAL-Exodia.md#vergleich-mit-dem-klassiker)

[KI-FINAL-Exodia V2](Themen/KI-FINAL-Exodia-V2.md) reagiert auf die ersten Joey-Testduelle mit der KI-Version.

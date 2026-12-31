# FINAL × Exodia · Testdeck 1

[Deckdatei](../Decks/FINAL-Exodia.ydc) · [Kartenliste](FINAL-Exodia.txt)

Eigenentwurf für Joey the Passion. 45 Karten mit 20 Monstern, 15 Zaubern und 10 Fallen. Keine Fusionen. 15 Karten zum Wechseln. Alle Karten wurden mit card_pack und den englischen Kartentexten der lokalen Spielversion geprüft. Import und Gewinnquote im Spiel sind offen. Die drei Carl-Decks dienten als konkrete Gegnerprofile.

## Die ersten Züge

1. Setze Nimble Momonga gegen Angriffe. Bei Zerstörung im Kampf und Ablage auf dem Friedhof gibt es 1.000 LP und die Möglichkeit, weitere Exemplare aus dem Deck zu holen. Mystic Tomato kann nach Kampftod Sangan oder Witch of the Black Forest aufs Feld bringen. Beide suchen beim Übergang vom Feld auf den Friedhof jedes Exodia-Teil auf die Hand.
2. Prüfe mit The Forceful Sentry die gegnerische Hand. Entferne je nach Lage Card Destruction, Harpie's Feather Duster oder Jinzo. Pot of Greed beschleunigt beide Siegwege. Wirf für Graceful Charity oder Magic Jammer möglichst nur entbehrliche Karten ab. Halte den Kopf bei drohendem Handverlust möglichst lange im Deck.
3. Lege nur eine Schicksalstafel. Aktiviere sie möglichst in der gegnerischen End Phase, solange die End-Phase-Auflösung noch möglich ist. Die Buchstaben kommen in vier gegnerischen Endphasen aus Hand oder Deck. Vor jedem Schritt muss ein Feld frei sein. Beim letzten Buchstaben belegt FINAL alle fünf Plätze. Verbrauche verdeckte Schutzkarten rechtzeitig. Maryokutai schützt im gegnerischen Zug gegen einen Zauber von der Monsterzone aus.
4. Eine zweite Tafel ist Reserve. Wird die Reihe unterbrochen, landen die übrigen Teile im Friedhof. Prüfe vor einem Neustart, ob jeder Buchstabe wieder in Hand oder Deck ist. Sind bereits mehrere Buchstaben verloren, konzentriere dich auf Exodia.

## Wenn etwas fehlt

| Verlust | Spielzug |
|---|---|
| Arm oder Bein im Friedhof | Backup Soldier braucht mindestens fünf Monster im eigenen Friedhof und holt bis zu drei passende Nicht-Effektmonster. Bei erfüllter Bedingung auf Soul Release oder Gravedigger Ghoul reagieren, bevor die Teile verschwinden. |
| Exodias Kopf im Friedhof | Penguin Soldier vorher verdeckt bereitlegen. Den Kopf mit Monster Reborn aufs Feld holen, dann Penguin Soldier aufdecken und den Kopf zurück auf die Hand geben. The Shallow Grave ist eine Alternative, wenn beide Friedhöfe ein Monster bieten. Sie gibt auch dem Gegner ein Monster. |
| Buchstabe im Friedhof | Magician of Faith holt einen Zauber zurück. The Shallow Grave kann die Magierin verdeckt zur erneuten Nutzung zurückholen. |
| Tafel oder Backup Soldier im Friedhof | Mask of Darkness holt eine Falle zurück. |
| Needle Worm trifft Penguin Knight direkt aus dem Deck | Der Ritter mischt den eigenen Friedhof ins Deck zurück. Das rettet auch Buchstaben und Kopf, setzt aber den Zähler für Backup Soldier zurück. Handabwurf löst ihn nicht aus. |
| Verbannte Monster | Miracle Dig aus dem Side Deck braucht mindestens fünf eigene verbannte Monster und legt drei in den Friedhof zurück. Danach ist ein weiterer Rückholschritt nötig. |
| Verbannte Tafel oder Buchstaben | Miracle Dig hilft hier nicht. Ohne zweite spielbare Kopie bleibt Exodia. Eine Reserve im Side Deck muss vor dem Duell eingewechselt werden. |

## Wechselvorschläge für jeweils 45 Karten

Jede Zeile geht vom ursprünglichen Deck aus. Bei mehreren Gefahren zuerst die häufigste Verlustursache abdecken.

| Gegner | Hinein | Heraus |
|---|---|---|
| Carl mit Friedhofsentfernung und Handverlust | Kycoo, Magic Jammer, Nobleman of Crossout, Dark Hole | Upstart Goblin, Scapegoat, 1 Waboku, 1 Solemn Judgment |
| Wiederholt viele verbannte Monster | Miracle Dig, zweiter Penguin Knight | Upstart Goblin, 1 Waboku |
| Gezieltes Verbannen der Buchstaben | Zweiter Satz I, N, A, L | Upstart Goblin, Mystic Tomato, Scapegoat, 1 Waboku |
| Joey mit hohem Angriffsdruck | Nightmare's Steelcage, Gravity Bind | Penguin Knight, The Forceful Sentry |
| Lebenspunkteschaden durch dauerhafte Karten | Mystical Space Typhoon, Solemn Wishes, Prohibition | Upstart Goblin, Scapegoat, 1 Solemn Judgment |

**Gegen Carl.** Der eigene offene Kycoo sperrt gegnerisches Verbannen aus den Friedhöfen. Banisher of the Light umgeht das, weil Karten den Friedhof gar nicht erreichen. Entferne ihn zuerst mit Raigeki oder gib ihn mit Penguin Soldier zurück. Gegen verdeckte Morphing Jars und Needle Worm hilft Nobleman of Crossout. Der Effekt kann gleichnamige Flipmonster auch aus deinem Deck entfernen. Magic Jammer trifft Card Destruction, aber keinen Morphing Jar. Jinzo schaltet Tafel und Fallen aus. Seine normale Beschwörung kann Solemn Judgment verhindern, später helfen Raigeki oder Penguin Soldier. Gegen Fire Princess und direkten Schaden die halben LP für Judgment sparsam einsetzen.

**Platzmanagement.** Gravity Bind, Solemn Wishes und Prohibition eignen sich besonders für den Exodia-Plan. Für FINAL müssen sie rechtzeitig weichen, etwa durch eigenen Mystical Space Typhoon. Prohibition wirkt nur auf noch nicht ausgespielte Karten. Mystical Space Typhoon annulliert keinen bereits aktivierten normalen Zauber.

## Nachbauen

Im Projektordner mit Python 3 und einem freien Zieldateinamen ausführen.

```sh
python3 bauen.py Themen/FINAL-Exodia.txt Testdeck.ydc
```

Der Generator prüft Namen, allgemeine Stückzahlen und Rücklesen. Spielinterne Limitierungen und die eigene Kartensammlung müssen beim Import geprüft werden.

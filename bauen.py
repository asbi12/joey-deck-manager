"""Erzeugt eine neue YDC aus einer UTF-8-Liste. Vorhandene Dateien bleiben erhalten."""
import csv
import struct
import sys
from pathlib import Path
from collections import Counter
from einordnen import lesen

def bauen(quelle, ziel):
    with Path(__file__).with_name('Karten.csv').open(encoding='utf-8-sig') as f:
        ids = {r['English']: int(r['ID']) for r in csv.DictReader(f, delimiter=';')}
    zonen = {}
    for zeile in quelle.read_text(encoding='utf-8-sig').splitlines():
        zeile = zeile.strip()
        if not zeile or zeile.startswith('#'):
            continue
        if zeile.startswith('['):
            if zeile in zonen:
                raise ValueError(zeile)
            stapel = zonen[zeile] = []
        else:
            zahl, name = zeile.split(maxsplit=1)
            if int(zahl) not in (1, 2, 3):
                raise ValueError(zeile)
            stapel.extend([ids[name]] * int(zahl))
    if list(zonen) != ['[Hauptdeck]', '[Fusion]', '[Side]']:
        raise ValueError('Bereiche oder Reihenfolge prüfen')
    h, f, s = zonen.values()
    if not (40 <= len(h) <= 80 and len(s) <= 15 and max(Counter(h+f+s).values()) <= 3):
        raise ValueError('Kartenzahlen prüfen')
    daten = bytes.fromhex('01f312005754cb3f')
    for zone in zonen.values():
        daten += struct.pack(f'<{1+len(zone)}H', len(zone), *zone)
    with ziel.open('xb') as out:
        out.write(daten)
    if lesen(ziel)[1] != list(map(Counter, zonen.values())):
        raise ValueError('Fehler beim Rücklesen')
    print(ziel, len(daten), 'Bytes', [len(z) for z in zonen.values()])

if __name__ == '__main__':
    bauen(Path(sys.argv[1]), Path(sys.argv[2]))

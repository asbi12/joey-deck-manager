"""Vergleicht eine oder mehrere externe YDC-Dateien ohne Import."""
import struct
import sys
from collections import Counter
from pathlib import Path


def lesen(p):
    data = p.read_bytes()
    if data[:8] != bytes.fromhex('01f312005754cb3f'):
        raise ValueError('Unbekannter Dateikopf')
    pos = 8
    zones = []
    for _ in range(3):
        n, = struct.unpack_from('<H', data, pos)
        zones.append(Counter(struct.unpack_from(f'<{n}H', data, pos + 2)))
        pos += 2 + 2*n
    if pos != len(data):
        raise ValueError('Unerwartete Restdaten')
    return data, zones


def abstand(a, b):
    return sum(max(sum(x.values()), sum(y.values())) - sum((x & y).values())
               for x, y in zip(a, b))


def vergleichen(path):
    raw, a = lesen(path)
    print(f'\n{path.name} · Hauptdeck / alle Bereiche')
    rows = []
    for name, (original, b) in archiv.items():
        n = max(sum(a[0].values()), sum(b[0].values()))
        common = sum((a[0] & b[0]).values())
        total = sum(max(sum(x.values()), sum(y.values())) for x, y in zip(a, b))
        d = abstand(a, b)
        status = 'bytegleich' if raw == original else 'deckgleich' if not d else ''
        rows.append((d/max(total, 1), name, common, n, total-d, total, status))
    breite = max(map(len, archiv))
    for _, name, k, n, s, t, status in sorted(rows):
        print(f'{name:{breite}} {k}/{n} {k/max(n,1):.2%}   {s}/{t} {s/max(t,1):.2%} {status}')
    if min(rows)[0] == 0:
        return
    for name, folge in [('Carl', carl), ('Asbi', reihe)]:
        print(f'Mögliche Intervalle der {name}-Reihe nach zusätzlichen Änderungen')
        intervalle(a, folge)


def intervalle(a, reihe):
    scores = []
    for l, r in zip(reihe, reihe[1:]):
        x, y = archiv[l][1], archiv[r][1]
        u, v = abstand(x, a), abstand(a, y)
        scores.append((u+v-abstand(x, y), u+v, l, r, u, v))
    for extra, _, l, r, u, v in sorted(scores):
        print(f'{l} → {r}   +{extra}   Abstände {u} und {v}')


archiv = {p.stem: lesen(p) for p in Path(__file__).with_name('Decks').glob('*.ydc')}
carl = ['deck_Carl', 'CarlDeck_2024-10', 'CarlDeck2026']
# Die 2026er-Spielvariante ohne verbotene Karten gehört nur in den direkten Vergleich.
reihe = [
    'AsbisDeck2020', 'AsbisDeck2023HDD1', 'AsbisDeck2023HDD2', 'AsbisDeck2023V4',
    'AsbisDeck2024V0', 'AsbisDeck2024V1', 'AsbisDeck2025', 'AsbisDeck2026',
]
if __name__ == '__main__':
    for arg in sys.argv[1:]:
        try:
            vergleichen(Path(arg))
        except (ValueError, OSError, struct.error) as error:
            print(arg, error, file=sys.stderr)

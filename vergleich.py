from pathlib import Path
import csv,struct,json
from collections import Counter
cards={int(r[0]):r[1:] for r in list(csv.reader(open('Karten.csv',encoding='utf-8-sig'),delimiter=';'))[1:]}
decks={}
with open('Decklisten.csv','w',encoding='utf-8-sig') as file:
 w=csv.writer(file,delimiter=';')
 w.writerow('Deck Bereich Anzahl ID Englisch Deutsch Typ ATK DEF Passwort'.split())
 for p in sorted(Path('Decks').glob('*.ydc')):
  b=p.read_bytes()
  j=8
  decks[p.stem]=[]
  for zone in ['Hauptdeck','Fusion','Side']:
   n=struct.unpack_from('<H',b,j)[0]
   c=Counter(struct.unpack_from(f'<{n}H',b,j+2))
   decks[p.stem].append(c)
   j+=2+2*n
   for x,k in c.items():w.writerow([p.stem,zone,k,x,*cards[x]])
  assert j==len(b)
a=decks['AsbisDeck2026'][0]
print(len(a),Counter(cards[x][2] for x in a.elements()))
for key,(b,*_) in decks.items():
 n=sum((a&b).values())
 print(key,n)
 if n==60:
  for c in [a-b,b-a]:print([cards[x][0] for x in c.elements()])
Path('Vergleich.html').write_text(Path('vorlage.html').read_text().replace('DATEN',json.dumps([cards,decks])))

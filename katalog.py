import sys,csv
f=open(sys.argv[1],'rb')
t=bytes(i//16+i%16*16 for i in range(256))
a=f.read(7000).translate(t)
import struct
f.seek(956236)
def unpack(b):
 out=bytearray(4096);it=iter(b)
 try:
  while True:
   flags=next(it)
   for i in range(8):
    if flags>>i&1:out.append(next(it))
    else:
     x,y=next(it),next(it)
     k=(x+(y//16)*256+18-len(out))%4096-4096
     for _ in range(3+y%16):out.append(out[k])
 except StopIteration:return out[4096:]
D={}
for i in range(23):
 n,m=struct.unpack_from('<II',a.translate(t),272+268*i)
 b=f.read(m);D[i]=b if n==m else unpack(b)
 assert len(D[i])==n
def idx(x):return struct.unpack_from('<H',D[13],2*x)[0]
def name(x,l=14):return D[l][64*idx(x):][:64].split(b'\0')[0].decode('cp1252','replace')

with open('Karten.csv','w',encoding='utf-8-sig') as file:
 w=csv.writer(file,delimiter=';')
 w.writerow(['ID','English','Deutsch','Typ','ATK','DEF','Passwort'])
 for i in range(1,1115):
  x=struct.unpack_from('<H',D[6],2*i)[0]
  if x>=2048 or idx(x)!=i:continue
  v=struct.unpack_from('<I',D[22],4*i)[0]
  typ={2:'Zauber',66:'Falle'}.get(v>>23,'Monster')
  def stat(n):return '' if typ!='Monster' else '?' if n==511 else n*10
  w.writerow([x,name(x),name(x,16),typ,stat(v>>9&511),stat(v&511),D[21][4*i:4*i+4].hex().replace('ffffffff','')])

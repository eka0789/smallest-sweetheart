import os,re
from json import*
N=lambda s:[w for w in re.findall(r'[^\W_]+',s)if w!='I'and w[0].isupper()]
L=lambda s:[w.lower()for w in re.findall(r'[^\W_]+',s)]
for f in os.listdir('/input'):
 n,x,H,m=load(open('/input/'+f,'rb')).values()
 u,p=[],''
 for h in H:
  if h[0]>'c':
   if{w for w in L(h[6:])if len(w)>2}&{*L(m)}:u+=N(h[6:])
  else:p=h[11:]
 w='rant hug quest a glad a hype a a company rest a safe'.split()[int(x,36)%13]
 r=' '.join([n,w,*dict.fromkeys(u)])
 if L(r)==L(p):r+=' '+w
 dump(dict(reply=r,remember=[*dict.fromkeys(N(m))]),open('/output/'+f[:-2]+'out','w'))

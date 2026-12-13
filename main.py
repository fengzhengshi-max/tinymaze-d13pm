import os
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0];L=open(I+'/'+f).read().split();p=1;o=''
while L[p:]:
 R,C=map(int,L[p:p+2]);rows=L[p+2:(p:=p+R+2)];a='#'*-~C;g=a+'#'.join(rows)+a
 s,e=map(g.index,'SE');q=seen={s};d=0
 while q and e not in q:
  q={x+t for x in q for t in(1,-1,-~C,~C)if g[x+t]!='#'}-seen;seen|=q;d+=1
 o+=f'{[-1,d][e in q]}\n'
open(O+'/'+f[:-2]+'out','w').write(o)

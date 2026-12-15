import os
from bisect import*
g=os.getenv
i=g('MAKEFUN_INPUT_DIR','/input')
p=os.listdir(i)[0]
d=map(int,open(i+'/'+p).read().split())
o=''
for _ in range(next(d)):
 t=[]
 for x in[next(d)for _ in range(next(d))]:
  j=bisect_left(t,x);t[j:j+1]=[x]
 o+=str(len(t))+'\n'
open(g('MAKEFUN_OUTPUT_DIR','/output')+'/'+p[:-3]+'.out','w').write(o)
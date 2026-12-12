from bisect import*
from os import getenv,listdir
i=getenv("MAKEFUN_INPUT_DIR","/input")
o=getenv("MAKEFUN_OUTPUT_DIR","/output")
f=listdir(i)[0]
a=map(int,open(i+"/"+f,"rb").read().split())
r=[]
for _ in range(next(a)):
 t=[]
 for _ in range(next(a)):
  x=next(a);p=bisect_left(t,x)
  if p==len(t):t+=[x]
  else:t[p]=x
 r+=str(len(t)),
open(o+"/"+f[:-3]+".out","w").write("\n".join(r)+"\n")

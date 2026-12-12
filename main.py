from bisect import*
import os
i=os.getenv("MAKEFUN_INPUT_DIR","/input")
o=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
f=os.listdir(i)[0]
a=map(int,open(i+"/"+f).read().split())
r=""
for _ in range(next(a)):
 t=[]
 for _ in range(next(a)):
  x=next(a);p=bisect_left(t,x);t[p:p+1]=x,
 r+=f"{len(t)}\n"
open(o+"/"+f[:-2]+"out","w").write(r)

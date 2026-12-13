import os
I=os.getenv("MAKEFUN_INPUT_DIR","/input");O=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
n=os.listdir(I)[0];t=open(I+"/"+n).read().split();i=1;r=[]
for _ in range(int(t[0])):
 R,C=map(int,t[i:i+2]);i+=2;g=t[i:i+R];i+=R;W=C+2;o=s=e=0
 for y,row in enumerate(g):
  for x,ch in enumerate(row):
   b=1<<(y*W+x+1)
   if ch!="#":o|=b
   if ch=="S":s=b
   if ch=="E":e=b
 f=v=s;d=0
 while f and not f&e:
  f=((f<<1)|(f>>1)|(f<<W)|(f>>W))&o&~v;v|=f;d+=1
 r.append(d if f else -1)
os.makedirs(O,exist_ok=1)
open(O+"/"+n.rsplit(".",1)[0]+".out","w").write("\n".join(map(str,r))+"\n")

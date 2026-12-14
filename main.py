import os
E=os.getenv
i,o=E('MAKEFUN_INPUT_DIR','/input'),E('MAKEFUN_OUTPUT_DIR','/output')
f,=os.listdir(i);a=open(i+'/'+f).read().split();p=1;r=''
while a[p:]:
 R,C=map(int,a[p:p+2]);p+=2;C+=1;g='#'.join(a[p:p+R])+'#'*C;p+=R;d={g.find('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-C,x+C:
   if g[y]!='#'and y not in d:d[y]=d[x]+1;q+=[y]
 r+=f"{d.get(g.find('E'),-1)}\n"
open(o+'/'+f[:-2]+'out','w').write(r)
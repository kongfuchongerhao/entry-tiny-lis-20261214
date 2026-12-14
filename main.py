import glob,bisect
p,=glob.glob('/input/*')
a=map(int,open(p).read().split()[1:])
w=open('/output/'+p[7:-2]+'out','w').write
for n in a:
 d=[]
 while n:n-=1;i=bisect.bisect_left(d,x:=next(a));d[i:i+1]=[x]
 w(f'{len(d)}\n')
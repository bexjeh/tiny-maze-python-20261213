import glob
p,=glob.glob('/input/*')
a=[*open(p)][1:]
q=open(f'/output/{p[7:-2]}out','w')
while a:
 R,W=map(int,a.pop(0).split());W+=1
 s=('#'*W+''.join(a[:R]))*2;a=a[R:]
 E=s.find('E');v=f={s.find('S')};d=0
 while f and E not in v:d+=1;f={j for i in f for j in(i-1,i+1,i-W,i+W)if s[j]>'#'}-v;v|=f
 q.write(f'{d*(E in v)or-1}\n')
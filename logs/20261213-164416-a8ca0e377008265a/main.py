a=int(input())
dic={}
for i in range (a):
  x,y=input().split()
  dic[x]=y
n=int(input())
r={}
for k,v in dic.items():
  if int(v)>n:
    r[k]=v

if r=={}:
  print("EMPTY")
else:
  for k,v in r.items():
    print(f"{k} {v}")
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
print(sorted(r))
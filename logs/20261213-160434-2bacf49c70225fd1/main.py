dic={}
a=input().split()
for i in range(0,len(a),2):
  dic[a[i]]=a[i+1]
d={}
a=int(input())
for k,v in dic.items():
  if int(v)>a:
    d[k]=int(v)
print(d)
    
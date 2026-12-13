dic={}
a=list(map(int,input().split()))
a.sort()
for i in range (len(a)):
  if i in dic:
    dic[i]+=1
  else:
    dic[i]=1
  print(dic[i])
ss=0
for k,v in dic.items():
  if v>ss:
    ss=v
for i in dic.keys():
  if dic[i]==ss:
    print(i)
    break
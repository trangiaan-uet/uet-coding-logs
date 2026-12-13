dic={}
a=list(map(int,input().split()))
a.sort()
for i in range (len(a)):
  if i in dic:
    dic[i]+=1
  else:
    dic[i]=0
ss=0
for x in dic.values():
  if x>ss:
    ss=x
for i in dic.values():
  if not i -ss:
   print (str(i).values())
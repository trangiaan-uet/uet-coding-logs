n=int(input())
a=list(tuple(input().split('\n')))
dic={}
for i in a:
  if a[i][0] in dic:
    dic[a[i][0]]+=1
  else:
    dic[a[i][0]]=1
print(dic)
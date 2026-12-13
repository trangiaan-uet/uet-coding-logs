n=int(input())
a=list(tuple(input().split('\n')))
dic={}
for i in a:
  if i[0] in dic:
    dic[i[0]]+=1
  else:
    dic[i[0]]=1
print(dic)
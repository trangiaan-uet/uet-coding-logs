dic={}
a=list(input().split())
for i in a:
  if(i>='a'and i<='z'):
   dic[i+1]=i
print(dic)
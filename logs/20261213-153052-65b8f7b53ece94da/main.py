dic={}
a=list(input().split())
for i in a:
  if(i>='0'and i<='9'):
   dic[a[i]]=a[i-1]
print(dic)
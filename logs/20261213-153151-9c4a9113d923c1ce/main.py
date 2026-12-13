dic={}
a=list(input().split())
for i in range(len(a)):
  if(a[i]>='0'and a[i]<='9'):
   dic[a[i]]=a[i-1]
print(dic)
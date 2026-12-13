dic={}
a=list(input().split())
for i in range(0,len(a),2):
   dic[a[i+1]]=a[i]
print(dic)
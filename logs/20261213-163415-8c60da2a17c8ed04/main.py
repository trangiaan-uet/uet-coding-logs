n=int(input())
dic={}
for i in range (n):
   a,b=input().split()
   if a in dic :
     dic[a]+=b
   else:
     dic[a]=b
print(dic)
  
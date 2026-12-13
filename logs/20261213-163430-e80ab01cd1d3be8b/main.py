n=int(input())
dic={}
for i in range (n):
   a,b=input().split()
   if a in dic :
     dic[a]+=int(b)
   else:
     dic[a]=int(b)
print(dic)
  
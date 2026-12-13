n=int(input())
dic={}
for i in range (n):
   a,b=input().split()
   if a in dic :
     dic[a]+=1
   else:
     dic[a]=1
print(dic)
  
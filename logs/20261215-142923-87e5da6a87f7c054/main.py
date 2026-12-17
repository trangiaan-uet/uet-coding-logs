a=input()
n=int(input())
ss=""
def near9(l,r):
   global a
   s=0
   for i in range(l,r+1):
     if int(a[i])>=s:
       s=int(a[i])
   for i in range(l,r+1):
     if int(a[i])==s:
       return a[i],i
l=0
r=len(a)-n
while(len(ss)<n):
  x,y=near9(l,r)
  ss+=x
  l=y+1
  r=r+1
print(ss)
  
  
  
  
a=list(map(int,input().split()))
k=int(input())
a.sort()
b=[]
for i in range (len(a)):
  for j in range ((len(a))-1,i,-1):
    if a[i]+a[j]==k:
      #if (a[i],a[j]) in b:
       # continue 
      b.append((a[i],a[j]))
print(b)     

  
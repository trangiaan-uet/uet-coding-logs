sum=0
a=list(map(int,input().split()))
for i in range (1,len(a)-1):
  if a[i]>a[i-1] and a[i]>a[i+1]:
    sum+=a[i]
print(sum)
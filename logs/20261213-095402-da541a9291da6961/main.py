a=list(map(int,input().split()))
sum=0
for k in a:
  sum+=a[k]
  a[k]=sum
print(a)  
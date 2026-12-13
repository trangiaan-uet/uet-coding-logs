a=list(map(int,input().split()))
sum=0
for k in len(a):
  sum+=a[k]
  a[k]=sum
print(a)  
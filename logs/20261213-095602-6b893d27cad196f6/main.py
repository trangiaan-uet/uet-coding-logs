a=list(map(int,input().split()))
sum=0
for k in range(len(a)):
  sum+=a[k]
  a[k]=sum
print(a)  
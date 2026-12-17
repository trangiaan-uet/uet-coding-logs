def tk(arr,l,r,t):
  l=0
  r=len(arr)-1
  while l<=r:
    mid=(l+r)//2
    if arr[mid]>t:
      r=mid
    elif arr[mid]<t:
      l=mid
    elif arr[mid]==t and l=:
      return mid
  return -1
a=list(map(int,input().split()))
l=0
r=len(a)-1
tar=int(input())
print(tk(a,l,r,tar))
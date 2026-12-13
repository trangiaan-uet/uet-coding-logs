def timso(ds, a):
  for i in range len(ds):
    if ds[i]==k:
      return i+1
  return -1
dsach=list(map(int,input().split()))
k=int(input())
print(timso(dsach,k))
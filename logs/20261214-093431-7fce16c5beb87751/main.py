def bbsort(arr):
  for i in range (len(arr)):
    for j in range (len(arr)-i):
      if a[j]>a[j+1]:
        a[i],a[j+1]=a[j+1],a[j]
  return arr 
a=list(map(int,input().split()))
print(bbsort(a))
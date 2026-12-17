def bbsort(arr):
  for i in range (len(arr)):
    for j in range (len(arr)-i-1):
      if arr[j]>arr[j+1]:
        arr[j],arr[j+1]=arr[j+1],arr[j]
  return arr 
a=list(map(int,input().split()))
bbsort(a)
for i in range (len(a)):
  print(a[i],sep=" ")
try:
   x=int(input())
except ValueError:
   pass
arr=list(map(int,input().split()))
a=[]
for i in range (len(arr)-1,-1,-1):
  if arr[i]==7:
    a.append(i)
if a==[]:
   print("Not found")
else:
  print(*a)
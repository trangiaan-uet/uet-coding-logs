def countx(arr ,xx):
  c=0
  for i in range (len(arr)):
    if(arr[i]==xx):
      c+=1
  return c
a=list(map(int,input().split()))
x=int(input())
print(countx(a,x))
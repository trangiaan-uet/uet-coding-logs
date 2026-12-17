
def xh(a):
  global arr 
  sum=0
  for i in range (len(arr)):
    if a==arr[i]:
      sum+=1
  return sum
arr=list(map(int,input().split()))
arr.sort(key=xh(),reverse=True)
print (arr[0])
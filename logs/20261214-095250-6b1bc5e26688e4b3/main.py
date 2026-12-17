
def xh(a):
  global arr 
  sum=0
  for i in range (len(arr)):
    if a==arr[i]:
      sum+=1
  return sum
arr=list(map(int,input().split()))
ab=arr.copy()
ab.sort(key=xh,reverse=True)
print(f"{ab[0]} xuat hien nhieu nhat, som nhat, {xh(ab[0])} lan")
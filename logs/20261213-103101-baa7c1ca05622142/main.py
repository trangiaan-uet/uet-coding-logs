a=tuple(map(int,input().split()))
print(a[0])
print(a[len(a)-1])
s=()
for i in range (len(a)-1,0,-1):
  s+=(str(a[i]),)
print(s)
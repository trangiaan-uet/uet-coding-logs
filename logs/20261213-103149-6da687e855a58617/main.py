a=tuple(map(int,input().split()))
s=()
for i in range (len(a)-1,0,-1):
  s+=(str(a[i]),)
print(a[0],a[len(s)-1],s)
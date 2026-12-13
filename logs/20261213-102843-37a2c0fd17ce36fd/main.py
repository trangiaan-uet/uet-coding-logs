a=tuple(map(int,input().split()))
print(a[0])
print(a[len(a)-1])
s=()
for i in range (len(a)-1,-1,-1):
  s.append(a[i])
print(s)
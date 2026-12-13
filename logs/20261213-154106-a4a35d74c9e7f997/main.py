tu=tuple(map(int,input().split()))
tu1=()
tu2=()
for i in tu:
  if not i%2:
    tu1+=(i,)
  else:
    tu2+=(i,)
print(tu1)
print(tu2)
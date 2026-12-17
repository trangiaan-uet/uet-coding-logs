import ast
arr=ast.literal_eval(input())
chan=[]
le=[]
for i in range (len(arr)):
  if not arr[i]%2:
    chan.append(arr[i])
  else:
    le.append(arr[i])
chan.sort()
le.sort(reverse=1)
tt=chan+le
print(tt)
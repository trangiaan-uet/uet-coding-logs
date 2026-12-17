arr=input()
chan=[]
le=[]
for i in range (len(arr)):
  if arr[i]%2==0:
    chan.append(arr[i])
  else:
    le.appens(arr[i])
chan.sort()
le.sort(reverse=1)
tt=chan+le
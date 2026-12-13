def tang():
  global a
  ss=0
  for i in a:
    if i<=ss:
      return 0
      ss=i
  return 1
def giam():
  global a
  ss=10**7
  for i in a:
    if i>=ss:
      return 0
      ss=i
  print(ss)
  return 1
a=list(map(int,input().split()))
if tang()==1:
  print("Tang")
elif giam()==1:
  print("Giam")
else:
  print("Vo danh")
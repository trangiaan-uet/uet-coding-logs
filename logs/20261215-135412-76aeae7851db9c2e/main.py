import ast 
a=ast.literal_eval(input())
b=ast.literal_eval(input())
c=[]
boo=0
for i in b:
  min=10**7
  for x in a:
    if x[0]<=i and x[1]>=i:
      tong = x[1]-x[0]+1
      boo=1
      if tong <= min :
        min = tong
  if min != 10**7:
    c.append(min)
  if min == 10**7:
    c.append(-1)
print(c)
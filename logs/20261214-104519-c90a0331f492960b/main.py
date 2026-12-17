import ast 
a=ast.literal_eval(input())
b=ast.literal_eval(input())
c=[]
boo=0
for i in range (len(b)):
  min=10**7
  for x in a:
    if x[0]<=i and x[1]>=i:
      tong = x[0]-x[1]+1
      boo=1
      if tong <= min :
        min = tong
  if min != 10**7:
    c.append(min)
print(c)
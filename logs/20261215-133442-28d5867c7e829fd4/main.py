import math
import ast
a=ast.literal_eval(input())
r=0
lenmax=1
for i in range (len(a)):
  r=max(lenmax,r)
  lenmax=1
  ss=a[i]
  for j in range (i+1,len(a)):
    if ss<a[j]:
      lenmax+=1
      ss=a[i]
    else:
      break
print(r)    
      
    

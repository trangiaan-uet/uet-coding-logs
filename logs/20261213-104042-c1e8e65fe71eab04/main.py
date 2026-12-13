import ast 
a= ast.literal_eval(input())
b=ast.literal_eval(input())
for k,val in b.item():
  if k in a:
    a[k]+=val
  else:
    a[k]=val
print(sorted(a))
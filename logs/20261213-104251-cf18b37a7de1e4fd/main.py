import ast 
a= ast.literal_eval(input())
b=ast.literal_eval(input())
for k,val in b.items():
  if k in a:
    a[k]+=val
  else:
    a[k]=val
print(dict(sorted(a.items())))
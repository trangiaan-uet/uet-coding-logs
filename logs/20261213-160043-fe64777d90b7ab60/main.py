import ast 
dic=ast.literal_eval(input())
d={}
a=int(input())
for k,v in dic.items():
  if int(v)>a:
    d[k]=v
print(d)
    
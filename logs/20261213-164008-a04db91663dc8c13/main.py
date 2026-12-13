import ast 
dic=ast.literal_eval(input().split())
n=int(input())
r={}
for k,v in dic.items():
  if int(v)>n:
    r[k]=v
print(sorted(r))
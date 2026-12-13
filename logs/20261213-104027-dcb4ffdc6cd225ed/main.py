import art 
a= art.literal_eval(input())
b=art.literal_eval(input())
for k,val in b.item():
  if k in a:
    a[k]+=val
  else:
    a[k]=val
print(sorted(a))
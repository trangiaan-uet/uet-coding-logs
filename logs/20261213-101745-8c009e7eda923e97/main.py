d={}
for x in input().split():
  key,val=x.split(':')
  if key not in d:
    d[key]=[]
  d[key].append(val)
print(d)
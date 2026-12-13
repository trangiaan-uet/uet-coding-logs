d={}
for item in input().split():
  key,val=item.split(':')
  if key not in d:
    d[key]=[]
  d[key].append(val)
print(d)
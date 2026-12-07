def kt(x,y):
  if len(x)<4:
    return 0
  if(x.find(y)==-1):
    return 0
  return 1
def kt2(cho,x):
  for i in range(len(x)):
    if cho.find(x[i])==-1:
      return 0
  return 1
a=input()
a=a.lower()
b=input()
b=b.lower()
n=int(input())
sum=0
for i in range (1,n+1):
  s=str(input())
  print(s,end=" ")
  s=s.lower()
  if not kt(s,b) or not kt2(a,s):
    print(0,end="\n")
  elif not len(s)-4:
      print(1,end="\n")
      sum+=1
  else:
    sum+=len(s)
    if kt2(s,a):
      sum+=7
      print(7+len(s),end="\n")
    else:
      print(len(s),end="\n")
print(f"Total: {sum}")
  
    

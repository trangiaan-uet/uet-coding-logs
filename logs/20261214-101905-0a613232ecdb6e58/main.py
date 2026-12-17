a=[]
n=int(input())
for i in range (n):
  x=input()
  a.append(x)
  if x=="Nemo":
     vt=len(a)-1
if(vt==len(a)-1):
  print(f"{a[len(a)-2]} and {a[0]}")
elif(vt==0):
  print(f"{a[len(a)-1]} and {a[1]}")
else:
  print(f"{a[vt-1]} and {a[vt+1]}")
  
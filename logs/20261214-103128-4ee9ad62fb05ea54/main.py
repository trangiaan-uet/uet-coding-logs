a=input()
n=int(input())
maxx=0
for i in range (0,len(a)-n,1):
  if int(a[i:i+n])>maxx:
    maxx=int(a[i:i+n])
print (maxx)
  


a,b = input().split()
boo=True
if len(a)!=len(b):
    boo=False
arr=[(0,0)]*len(a)
for i in range (len(a)):
    arr[i]=(a[i],b[i])
for i in range(len(b)):
    for j in range(i+1,len(b)):
      #print(arr[i],arr[j],sep=" ")
      if arr[i][0]==arr[j][0] and arr[i][1]!=arr[j][1]:
              boo=False
      if arr[i][1]==arr[j][1] and arr[i][0]!=arr[j][0]:
                      boo=False

  
print(boo)
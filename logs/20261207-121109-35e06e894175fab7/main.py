def xh(a,b):
    arr=[0]*26
    for i in range (len(b)):
        arr[ord(b[i])-97]+=1 
    for i in range (len(a)):
        if not arr[ord(a[i])-97]:
            return False
    return True
x= input()
x=x.lower()
y=input()
y=y.lower()
print(xh(x,y))
print(xh(y,x))
"""dsach= list(map(int,input().split()))
  arr=[0]*26
    for i in range (len(b)):
        arr[ord(b[i])-97]+=1
    arr=[(0,0)]*len(a)
for i in range (len(a)):
    arr[i]=(a[i],b[i])
    arr[i][0]==arr[j][0] and arr[i][1]!=arr[j][1]:"""
        
    
    

def max(a,b):
    if(a>=b):
        return a
    else:
        return b
x,y = map(int,input().split())
print(max(x,y))
""""bai2
x,y = map(int,input().split())
print(y,x,sep=" ")
bai3
import math
def snt(a):
    if a<2:
        return 0
    if a==2 or a==3:
        return 1
    for i in range(2,math.isqrt(a)+1,1):
        if not a % i:
            return 0
            break
    return 1
b= int(input())
print(snt(b))
bai4
import math
def shh(a):
    sum=0
    for i in range (1,a):
        if not a%i:
            sum+=i
    if(not sum -a):
        return 1 
    else:
        return 0
    
b= int(input())
print(shh(b))
bai5
def tim(ds,kk):
    for i in range (len(ds)):
        if ds[i]==kk:
            return i
    return -1
dsach= list(map(int,input().split()))
k=int(input())
print (tim(dsach,k))
bai6
def gt(a):
    sum =1 
    for i in range(1, a+1,1):
        sum*=i
    return sum
b=int(input())
print ( gt(b))
bai7
def hamming (a,b):
    sum=0
    while(a>0 or b>0):
        if a%2 != b%2 :
            sum+= 1 
        a//=2
        b//=2
    return sum
x,y=map(int,input().split())
print( hamming (x,y))
bai8
def tong(a):
    sum=0
    while(a>0):
        sum=sum+a%10
        a//=10
    return sum
x=int(input())
print( tong(x))"""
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
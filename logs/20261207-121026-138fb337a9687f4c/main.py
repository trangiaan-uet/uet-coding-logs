import math
def snt(a):
    if a<2:
        return False
    if a==2 or a==3:
        return True
    for i in range(2,math.isqrt(a)+1,1):
        if not a % i:
            return False
            break
    return True
b= int(input())
print(snt(b))
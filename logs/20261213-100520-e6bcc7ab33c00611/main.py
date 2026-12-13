s=tuple(map(int,input().split()))
a=int(input())
a%=len(s)
s=s[k:]+s[:k]
print(s)
s=tuple(map(int,input().split()))
a=int(input())
a%=len(s)
s=s[a:]+s[:a]
print(s)
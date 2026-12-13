
def tim(ds,kk):
    for i in range (len(ds)):
        if ds[i]==kk:
            return i+1
    return -1
dsach= list(map(int,input().split()))
k=int(input())
print (tim(dsach , k))
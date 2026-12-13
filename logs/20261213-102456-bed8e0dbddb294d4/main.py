dic={'positives': 0, 'negatives': 0, 'zeros': 0}
a=list(map(int,input().split()))
for i in range(len(a)):
  if a[i]>0:
    dic['positives']+=1
  elif not a[i]:
    dic['zeros']+=1
  elif a[i]<0:
    dic['negatives']+=1
print(dic)
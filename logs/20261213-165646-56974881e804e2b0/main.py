dic={'name':'', 'age':''}
a= input()
b=input()
c=int(input())
if int(b[-4:])<=c:
  dic['name']=a
  dic['age']=c-int(b[-4:])
  print(dic)
else:
  print( f"Calculated age is negative ({c-int(b[-4:])})!")
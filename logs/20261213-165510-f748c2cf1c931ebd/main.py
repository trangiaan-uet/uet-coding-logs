dic={'name':'', 'age':''}
a= input()
print(a)
b=input()
c=int(input())
if int(b[-4:])>=c:
  dic['name']=a
  dic['age']=int(b[-4:])-c
print(dic)
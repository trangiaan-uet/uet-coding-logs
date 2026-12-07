def is_perfect_number(x:int):
  sum=0
  for i in range (1,x//2+1):
    if not x%i:
      sum+=i
  if(not sum - x):
     return True
  else:
     return False
     
a = int(input())
print(is_perfect_number(a))
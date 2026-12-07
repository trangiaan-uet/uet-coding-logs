def factorial(n: int):
  sum=1
  for i in range(1,n+1):
    sum*=i
  return sum
a = int(input())
print(factorial(a))
def fib(x):
 fib0=0
 fib1=1
 fib=1
 for i in range(2,x+1):
   fib=fib0+fib1
   fib0=fib1
   fib1=fib
 if not x:
   return 0
 return fib
a=int(input())
print(fib(a))
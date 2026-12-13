def hamming_distance(x: int, y: int):
  sum =0 
  while x>0 or y >0:
    if (x% 2 != y%2):
      sum+=1
    x//2
    y//2
  return sum
    
x, y = map(int, input().split())
print(hamming_distance(x, y))
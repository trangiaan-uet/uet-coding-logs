dic={}
a=list(input().split())
for i in range (0,len(a),2):
  dic[i+1]=i
print(dic)
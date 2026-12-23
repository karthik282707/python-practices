arr=list(map(int,input().split()))
pos=[]
for i in arr:
    if i != 0:
        pos.append(i)
while len(pos)<len(arr):
    pos.append(0)
print(pos)
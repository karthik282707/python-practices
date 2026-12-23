arr=list(map(int,input().split()))
dup=list()
for i in arr:
    if arr.count(i)>1 and i not in dup:
        dup.append(i)
print(dup)
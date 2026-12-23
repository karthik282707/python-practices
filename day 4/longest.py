num=list(map(int,input().split()))
num=set(num)
count=0
for i in num:
    if i-1 not in num:
        count+=1
        while i+1 in num:
            count+=1
            i+=1
        
print(count)
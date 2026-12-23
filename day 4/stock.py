stock=list(map(int,input().split()))
min_p=float('inf')
max_p=0
for price in stock:
    if price < min_p:
        min_p = price
    profit=price-min_p
    max_p=max(profit,max_p)
print(max_p)
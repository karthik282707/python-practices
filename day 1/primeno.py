n=int(input())
if n<=1:
    print("not prime")
else:
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            print("not prime")
            break
    else:
        print("prime")



for n in range(2, n + 1):
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            break
    else:
        print(n)

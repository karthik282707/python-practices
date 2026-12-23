print("abs,round,divmod,pow,sum,max,min,sum,sort")
operation=input()

match operation:
    case "abs":
        n1=float(input())
        print(abs(n1))
    case "round":
        n1=float(input())
        print(round(n1))
    case "divmod":
        n1=int(input())
        n2=int(input())
        print(divmod((n1),n2))
    case "pow":
        n1=int(input())
        n2=int(input())
        print(pow((n1),n2))
    case "sum":
        n1=int(input())
        n2=int(input())         
        print(sum(n1,n2))
    case "max":
        n1=list(map(int,input().split()))
        print(max(n1))
    case "min":
        n1=list(map(int,input().split()))
        print(min(n1))  
    case "sort":
        n1=list(map(int,input().split()))   
        n1.sort()
        print(n1)

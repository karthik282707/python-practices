while True:
    print("\nOperations: abs, round, divmod, pow, sum, max, min, sort, exit")
    operation = input("Enter operation: ")

    match operation:
        case "exit":
            print("Program ended.")
            break  # Stops the while loop and exits
        case "abs":
            n1 = float(input())
            print(abs(n1))
        case "round":
            n1 = float(input())
            print(round(n1))
        case "divmod":
            n1 = int(input())
            n2 = int(input())
            print(divmod(n1, n2))
        case "pow":
            n1 = int(input())
            n2 = int(input())
            print(pow(n1, n2))
        case "sum":
            n1 = list(map(int, input().split()))  # Updated so you can sum multiple numbers
            print(sum(n1))
        case "max":
            n1 = list(map(int, input().split()))
            print(max(n1))
        case "min":
            n1 = list(map(int, input().split()))
            print(min(n1))
        case "sort":
            n1 = list(map(int, input().split()))
            n1.sort()
            print(n1)
        case _:
            print("Invalid operation. Try again.")

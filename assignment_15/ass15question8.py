ChkDivisible = lambda No : No % 3 == 0 and No % 5 == 0

def main():
    Data = [3,2,5,6,7,15]
    Result = list(filter(ChkDivisible, Data))
    print("Result : ",Result)

if __name__ == "__main__":
    main()
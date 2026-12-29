ChkEven = lambda No : No % 2 == 0

def main():
    Data = [3,2,5,6,7]
    Result = list(filter(ChkEven, Data))
    print("Result : ",Result)

if __name__ == "__main__":
    main()
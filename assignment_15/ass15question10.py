CountEven = lambda No: No % 2 == 0

def main():
    Data = [3,2,5,6,7,4]
    Result = list(filter(CountEven, Data))
    count = len(Result)
    print("Count Of even Number is : ",count)

if __name__ == "__main__":
    main()
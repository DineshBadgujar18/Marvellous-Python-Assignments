from functools import reduce

Addition = lambda A, B: A + B

def main():
    Data = [3,2,5,6,7]
    Result = reduce(Addition, Data)
    print("Result : ",Result)

if __name__ == "__main__":
    main()
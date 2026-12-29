from functools import reduce

Product = lambda A, B: A * B

def main():
    Data = [3,2,5,6,7]
    Result = reduce(Product, Data)
    print("Result : ",Result)

if __name__ == "__main__":
    main()
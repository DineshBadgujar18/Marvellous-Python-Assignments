from functools import reduce

Mainimum = lambda A, B: A if A < B else B

def main():
    Data = [3,2,5,6,7]
    Result = reduce(Mainimum, Data)
    print("Result : ",Result)

if __name__ == "__main__":
    main()
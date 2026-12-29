square = lambda No : No * No

def main():
    Data = [3,2,5,6,7]
    Result = list(map(square, Data))
    print("Result : ",Result)

if __name__ == "__main__":
    main()
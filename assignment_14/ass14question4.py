minimum = lambda A ,B : A if A < B else B

def main():
    value1 = int(input("Enter First Number : "))
    value2 = int(input("Enter second number : "))
    ret = minimum(value1,value2)
    print("minimum number is : ",ret)

if __name__ == "__main__":
    main()
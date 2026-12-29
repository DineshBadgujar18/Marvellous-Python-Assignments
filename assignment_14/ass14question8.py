addition = lambda A ,B : A + B

def main():
    value1 = int(input("Enter First Number : "))
    value2 = int(input("Enter second number : "))
    ret = addition(value1,value2)
    print("addition of number is : ",ret)

if __name__ == "__main__":
    main()
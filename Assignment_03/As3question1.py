def multiplication(value1,value2):

    mul = value1 * value2
    return mul

def main():
    No1 = int(input("Enter Number 1:"))
    No2 = int(input("Enter Number 2:"))

    ans = multiplication(No1,No2)
    print("Multiplication is :",ans)

if __name__ == "__main__":
    main()

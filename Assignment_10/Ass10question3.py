def Factorial(No):
    i = 1
    Fact = 1

    while i <= No:
        Fact = Fact * i
        i = i + 1

    print(Fact)
def main():
    Value = int(input("Enter number: "))

    return Factorial(Value)

if __name__ == "__main__":
    main()

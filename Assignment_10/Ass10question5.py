def DisplayOdd(No):
    i = 1

    while i <= No:
        if i % 2 != 0:
            print(i)
        i = i + 1

def main():
    Value = int(input("Enter number: "))

    return DisplayOdd(Value)
if __name__ == "__main__":
    main()

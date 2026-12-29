def Addition(No):
    i = 1
    Sum = 0

    while i <= No:
        Sum = Sum + i
        i = i + 1

    print(Sum)
def main():

    Value = int(input("Enter number: "))

    return Addition(Value)

if __name__ == "__main__":
    main()
    

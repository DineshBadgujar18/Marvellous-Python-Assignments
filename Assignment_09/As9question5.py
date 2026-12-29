def ChkDivisible(No):
    if No % 3 == 0 and No % 5 == 0:
        print(No,"is Divisible by 3  and 5")
    else :
        print(No,"is Not Divisible by 3  and 5")

def main():
    value = int(input("Enter Number : "))
    return ChkDivisible(value)

if __name__ == "__main__":
    main()

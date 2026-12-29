def ChkPrime(No):
    if No <= 1:
        return False

    for i in range(2,No):
        if No % i == 0:
            return False

    return True

def main():
    value = int(input("Enter Number"))

    ans = ChkPrime(value)

    if ans == True:
        print("It is a prime no ")
    else: 
        print("It is Not Prime no")

if __name__ == "__main__":
    main()

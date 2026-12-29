ChkOdd = lambda No : No % 2 != 0

def main():
    value = int(input("Enter  Number : "))
    
    ret = ChkOdd(value)
    print(ret)

if __name__ == "__main__":
    main()
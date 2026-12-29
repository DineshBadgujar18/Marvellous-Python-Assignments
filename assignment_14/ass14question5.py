ChkEven = lambda No : No % 2 == 0

def main():
    value = int(input("Enter  Number : "))
    
    ret = ChkEven(value)
    print(ret)

if __name__ == "__main__":
    main()
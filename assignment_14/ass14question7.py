Divisible = lambda No : No % 5 == 0

def main():
    value = int(input("Enter  Number : "))
    
    ret = Divisible(value)
    print(ret)

if __name__ == "__main__":
    main()
def square(No):
    Sqr = No * No 
    print ("Square of ",No," is : ", Sqr)

def main():
    value = int(input("Enter Number : "))
    return square(value)

if __name__ == "__main__":
    main()

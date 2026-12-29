def Cube(No):
    Cub = No * No * No 
    print ("Cube of ",No," is : ", Cub)

def main():
    value = int(input("Enter Number : "))
    return Cube(value)

if __name__ == "__main__":
    main()

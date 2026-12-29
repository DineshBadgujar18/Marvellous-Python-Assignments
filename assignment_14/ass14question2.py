cube = lambda no : no * no * no

def main():
    value = int(input("Enter Number : "))
    ret = cube(value)
    print("cube is : ",ret)

if __name__ == "__main__":
    main()
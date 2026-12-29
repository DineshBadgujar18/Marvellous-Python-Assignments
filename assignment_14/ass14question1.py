square = lambda no : no * no 

def main():
    value = int(input("Enter Number : "))
    ret = square(value)
    print("square is : ",ret)

if __name__ == "__main__":
    main()
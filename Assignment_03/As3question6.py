from sys import getsizeof

def main():
    No = int(input("Enter a Number"))
    print("Data type of Number is : ",type(No))
    print("memory address of Number is : ",id(No))
    print("size in Byte of Number : ",getsizeof(No))


if __name__ == "__main__":
    main()

def ChkGreater(No1,No2):
    if No1 > No2:
        print(No1," is Greater")
    elif No2 > No1:
        print(No2,"is Greater")
    else:
        print("Numbes Are Equal")

def main():
    value1 = int(input("Enter First Number : "))
    value2 = int(input("Enter Second Number : "))

    return ChkGreater(value1,value2)

if __name__ == "__main__":
    main()

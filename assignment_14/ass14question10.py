Largest = lambda A, B, C: A if A >= B and A >= C else B if B >= A and B >= C else C

def main():
    value1 = int(input("Enter First Number : "))
    value2 = int(input("Enter second number : "))
    value3 = int(input("Enter third number : "))
    ret = Largest(value1,value2,value3)
    print("largest number is : ",ret)

if __name__ == "__main__":
    main()
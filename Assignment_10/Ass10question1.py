def Table(No):
    for i in range(1,11):
        ans = No * i
        print(ans) 
        

def main():
    value = int(input("Enter Number : "))
    return Table(value)

    
   

if __name__ == "__main__":
    main()


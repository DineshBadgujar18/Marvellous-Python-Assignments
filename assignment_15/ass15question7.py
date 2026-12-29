StringSize = lambda Name : len(Name) > 5

def main():
    Data = ["Marvellous","Python","Data","Dinesh","Dubai"]
    Result = list(filter(StringSize, Data))
    print("Result : ",Result)

if __name__ == "__main__":
    main()
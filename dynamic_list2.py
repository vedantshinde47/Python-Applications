def sumation(values):
    
    print("values from sumation function :",values)

def main():
    data = []

    size = int(input("enter no of elements: ")) 

    print("please enter the elements:")

    for i in range(size):
        no = int(input())
        data.append(no)

    sumation(data)

if __name__ == "__main__":
    main()
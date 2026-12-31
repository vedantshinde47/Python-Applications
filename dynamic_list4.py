def sumation(values):
    
    sum = 0
    
    for x in values:
        sum = sum + x
    
    print("sumation is :", sum)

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
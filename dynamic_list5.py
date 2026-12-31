def sumation(values):
    
    sum = 0
    
    for x in values:
        sum = sum + x
    
    return sum

def main():

    data = []

    answer = 0
    
    size = int(input("enter no of elements: ")) 

    print("please enter the elements:")

    for i in range(size):
        no = int(input())
        data.append(no)

    answer = sumation(data)

    print("sumation is :", answer)

if __name__ == "__main__":
    main()
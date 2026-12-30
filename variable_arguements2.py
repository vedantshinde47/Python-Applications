def display(*no):
    print(no)
    print(type(no))
    print(len(no))
    
def main():
    display(10,20.4,"yes",True)

if __name__ == "__main__":
    main()
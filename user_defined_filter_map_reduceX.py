def filterX(task, elements):
    result = []
    for no in elements:
        ret = task(no)

        if(ret == True):
            result.append(no)

    return result

def mapX(task, elements):
    result = []

    for no in elements:
        ret = task(no)
        result.append(ret)

    return result

def reduceX(task, elements):

    ret = 0

    for no in elements:
        ret = task(ret, no)

    return ret
        
check_even = lambda no : (no % 2 == 0)

increment = lambda no : no + 1

addition = lambda a,b : a + b

def main():
    data = [1,2,3,4,5,6,7,8,9]

    print("input data : ", data)

    fdata = list(filterX(check_even, data))

    print("data after filter : ", fdata) #2,4,6,8

    mdata = list(mapX(increment, fdata))

    print("data after filter : ", mdata) 

    rdata = reduceX(addition, mdata)
    print("data after reduce : ", rdata) #

if __name__ == "__main__":
    main()
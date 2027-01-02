import multiprocessing
import time
import os

def sum_cube(no):
    sum = 0 
    print("pid is :", os.getpid())
    for i in range(1,no+1):
        sum = sum + (i ** 3)
    return sum


def main():
    print("pid of main process is :", os.getpid())
    start_time = time.perf_counter()

    data = [10000000,20000000,30000000,40000000,50000000]
    
    result = []
    
    pobj = multiprocessing.Pool()

    result = pobj.map(sum_cube,data)

    pobj.close()

    pobj.join()
    
    end_time = time.perf_counter()

    print(result)
    
    print(f"time required is : {end_time-start_time:.4f}")


if __name__ == "__main__":
    main()
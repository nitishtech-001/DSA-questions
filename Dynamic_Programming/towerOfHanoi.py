
import time
import tracemalloc


def cal_time_storage(func):
    def wrapper(*args):
        # start time and storge calculation
        tracemalloc.start()
        start_time = time.perf_counter()

        func(*args)

        # stop time and calculate the storage and time
        end_time = time.perf_counter()
        current_memo, peak_memo = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        executon_time = end_time - start_time
        memory_used = peak_memo / (1024*1024) # in MB default is bytes
        print(f"Time taken :: {executon_time}")
        print(f"Memory Used :: {memory_used}")

    return wrapper

@cal_time_storage
def helper(*args):
    tower_of_henoi(*args)



def tower_of_henoi(n,S,H,D,step,memo={}):
    # base case when there is only one disk in source
    if n in memo:
        step[0] += memo[n]
        return 
    if n == 1:
        print(f"Move disk {n} from {S} to {D}.")
        step[0] += 1
        memo[n] = 1
        return 
    # 1. move the n-1 disk from source to helper
    tower_of_henoi(n-1,S, D, H, step)
    memo[n-1] = step[0]
    # 2. move nth disk from source to destination
    print(f"Move disk {n} from {S} to {D}.")
    step[0] += 1
    # 3. now source => helper and helper => source
    tower_of_henoi(n-1,H,S,D, step)

### TODO : Crete a webapp in which we can show the simulation of solving the tower of henoi after getting the step by this algotithm

if __name__ == "__main__":
    print("Tower of Henaoi")
    n = int(input("Enter number of disk ::: "))
   
    step =  [0]
    helper(n,"S","H","D",step)
    print("Total move :: ",step[0])
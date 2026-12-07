from time import perf_counter
import random
def binary_search(list, target):
    list.sort()
    low = 0
    high = len(list)-1
    while high > low:
        mid = (low+high)//2
        if list[mid] == target:
            return True, mid
        if list[mid] < target:
            low = mid//2
        if list[mid] > target:
            high = mid//2
    return False, -1
def linear_search(list, user_ask):
    in_list = False
    for i in range(len(list)):
        if list[i] == user_ask:    
            return True, i     
    if in_list == False:
        return False, -1
def generate_list(length, number_range):
    list = []
    for i in range(length):
        list.append(random.randint(0,number_range))
    return list
def choose_sort():
    sort_option = int(input("Choose search method, Linear (1) or Binary (2): "))
    target = int(input("What number are you searching for: "))
    if sort_option == 1:
        list = generate_list(10, 100)
        start = perf_counter()
        check, position = linear_search(list, target)
        end = perf_counter()
        time = end - start
        if check == True:
            print(f"{target} is in the list and is in position number {position}, this took {time*1000000} microseconds to find out")
        if check == False:
            print(f"{target} is not in the list, this took {time*1000000} microseconds to find out")

    if sort_option == 2:
        list = generate_list(10, 100)
        start = perf_counter()
        check, position = binary_search(list, target)
        end = perf_counter()
        time = end - start
        if check == True:
            print(f"{target} is in the list and is in position number {position}, this took {time*1000000} microseconds to find out")
        if check == False:
            print(f"{target} is not in the list, this took {time*1000000} microseconds to find out")
choose_sort()
        
    
        

        
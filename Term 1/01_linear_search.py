list = [1,3,10,6,9,1,8,0,1,125]
def linear_sort(list, user_ask):
    in_list = False
    for i in range(len(list)):
        if list[i] == user_ask:
            print(f"{list[i]} is in the list at index number {i} or position number {i+1}")       
            in_list = True     
    if in_list == False:
        print("Not in list")

linear_sort(list,1)
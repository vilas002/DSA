num_list = sorted(list(map(int,input("Enter number with space").split())))
target = int(input("Enter Number"))
#num_list = [2,3,4,5,6,7,8,9]
left = 0
right = len(num_list)-1

while left <= right:
    mid_value = (left+right)//2
    if num_list[mid_value] == target:
        print(num_list[mid_value], mid_value)
        break
    elif num_list[mid_value] < target:
        left = mid_value + 1
    else:
        left = mid_value -1

else:
    print("Not found")            
